"""Sample Spring file + a small Java highlighter for the IDE mocks. lines() -> list of [(role, text)] per line.
Roles: kw type fn call str num com doc ann const plain."""
import html, re

CODE = '''package dev.swayam.todo.service;

import dev.swayam.todo.model.Task;
import dev.swayam.todo.repo.TaskRepository;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;
import java.time.LocalDate;
import java.util.List;
import java.util.Optional;

/**
 * Business rules for tasks: due dates, priorities and the daily limit.
 */
@Service
public class TaskService {

    private static final int DAILY_LIMIT = 12;
    private final TaskRepository repo;

    public TaskService(TaskRepository repo) {
        this.repo = repo;
    }

    @Transactional(readOnly = true)
    public List<Task> dueToday() {
        return repo.findByDueDate(LocalDate.now());
    }

    @Transactional
    public Task add(String title, int priority) {
        // keep the list short: one screen of work per day
        if (dueToday().size() >= DAILY_LIMIT) {
            throw new IllegalStateException("Daily limit reached: " + DAILY_LIMIT);
        }
        Task task = new Task(title, priority, LocalDate.now());
        return repo.save(tsk);
    }

    public double completionRate() {
        List<Task> today = dueToday();
        if (today.isEmpty()) return 0.0;
        long done = today.stream().filter(Task::isDone).count();
        return (double) done / today.size();
    }
}'''

KW = set("package import public private protected static final class interface new return if else throw throws "
         "this void int long double boolean true false null for while try catch extends implements".split())
TOKEN = re.compile(r'(?P<com>//.*)|(?P<str>"(?:\\.|[^"])*")|(?P<ann>@\w+)|(?P<num>\b\d+(?:\.\d+)?\b)'
                   r'|(?P<id>[A-Za-z_]\w*)|(?P<ws>\s+)|(?P<p>.)')


def lines(code=CODE):
    out, doc, prev = [], False, ""
    for raw in code.split("\n"):
        toks = []
        if doc or raw.strip().startswith("/**"):
            doc = not raw.strip().endswith("*/"); out.append([("doc", raw)]); continue
        imp = raw.startswith(("package", "import"))
        for m in TOKEN.finditer(raw):
            k, t = m.lastgroup, m.group()
            if k == "id":
                rest = raw[m.end():].lstrip()
                if t in KW: k = "kw"
                elif imp: k = "plain"
                elif t.isupper() and len(t) > 1: k = "const"
                elif rest.startswith("(") and prev in ("type", "kw_decl"): k = "fn"
                elif rest.startswith("("): k = "call" if not t[0].isupper() else "type"
                elif t[0].isupper(): k = "type"
                else: k = "plain"
                if k == "type" and rest.startswith("(") and prev == "kw": k = "type"
            elif k in ("ws", "p"): k = "plain"
            toks.append((k, t))
            if k != "plain" or t.strip(): prev = "type" if (k == "type" or t in ("void", "int", "double", ">")) else k
        out.append(toks)
    return out


def render(toks, syn, marks=None):
    """HTML for one line. syn maps role -> css. marks: {text: css-class} wraps the first token equal to text."""
    marks = dict(marks or {}); s = ""
    for k, t in toks:
        e = html.escape(t); css = syn.get(k, "")
        cls = marks.pop(t, None)
        span = f'<span style="{css}">{e}</span>' if css else e
        s += f'<span class="{cls}">{span}</span>' if cls else span
    return s
