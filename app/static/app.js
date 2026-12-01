"use strict";

const $ = (id) => document.getElementById(id);
const form = $("student-form");
const rows = $("rows");
const message = $("message");

function show(text, kind) {
  message.textContent = text;
  message.className = kind || "";
}

async function api(path, options) {
  const res = await fetch(path, options);
  const body = await res.json().catch(() => ({}));
  if (!res.ok) throw new Error(body.error || `Request failed (${res.status})`);
  return body;
}

function cell(text) {
  const td = document.createElement("td");
  td.textContent = text;
  return td;
}

function renderRow(s) {
  const tr = document.createElement("tr");
  tr.append(cell(s.id), cell(s.name), cell(s.mark));
  const gradeTd = document.createElement("td");
  const badge = document.createElement("span");
  badge.className = "badge " + s.grade;
  badge.textContent = s.grade;
  gradeTd.append(badge);
  tr.append(gradeTd);

  const actions = document.createElement("td");
  actions.className = "actions-cell";
  const edit = document.createElement("button");
  edit.className = "small secondary";
  edit.textContent = "Edit";
  edit.onclick = () => startEdit(s);
  const del = document.createElement("button");
  del.className = "small danger";
  del.textContent = "Delete";
  del.onclick = () => removeStudent(s);
  actions.append(edit, del);
  tr.append(actions);
  return tr;
}

async function loadStudents() {
  const students = await api("/students");
  rows.replaceChildren(...students.map(renderRow));
  $("empty").hidden = students.length > 0;
}

function resetForm() {
  form.reset();
  $("student-id").value = "";
  $("form-title").textContent = "Add student";
  $("save-btn").textContent = "Add student";
  $("cancel-btn").hidden = true;
}

function startEdit(s) {
  $("student-id").value = s.id;
  $("name").value = s.name;
  $("mark").value = s.mark;
  $("form-title").textContent = `Edit student #${s.id}`;
  $("save-btn").textContent = "Save changes";
  $("cancel-btn").hidden = false;
  show("");
  $("name").focus();
}

async function removeStudent(s) {
  if (!confirm(`Delete ${s.name}?`)) return;
  try {
    await api(`/students/${s.id}`, { method: "DELETE" });
    show(`Deleted ${s.name}.`, "ok");
    await loadStudents();
  } catch (err) {
    show(err.message, "error");
  }
}

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  const id = $("student-id").value;
  const markText = $("mark").value;
  const payload = { name: $("name").value, mark: markText === "" ? null : Number(markText) };
  try {
    if (id) {
      await api(`/students/${id}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      show("Student updated.", "ok");
    } else {
      await api("/students", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify(payload),
      });
      show("Student added.", "ok");
    }
    resetForm();
    await loadStudents();
  } catch (err) {
    show(err.message, "error");
  }
});

$("cancel-btn").addEventListener("click", () => { resetForm(); show(""); });

$("run-btn").addEventListener("click", async () => {
  const btn = $("run-btn");
  const out = $("process-output");
  btn.disabled = true;
  out.className = "";
  out.textContent = "Running...";
  try {
    const data = await api(`/process?mode=${encodeURIComponent($("mode").value)}`);
    out.textContent = JSON.stringify(data, null, 2);
  } catch (err) {
    out.textContent = err.message;
  } finally {
    btn.disabled = false;
  }
});

loadStudents().catch((err) => show(err.message, "error"));
