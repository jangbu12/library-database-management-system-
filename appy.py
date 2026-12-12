
import sqlite3
import secrets
from pathlib import Path

from flask import (
    Flask, render_template_string, request,
    redirect, url_for, flash, session, abort
)

app = Flask(__name__)
app.secret_key = secrets.token_hex(32)

DB_PATH = Path(__file__).resolve().parent / "library.db"

TABLES = {
    "Students": "student_id",
    "Authors": "author_id",
    "Books": "book_id",
    "Loans": "loan_id",
    "Fines": "fine_id"
}


# DATABASE CONNECTION

def connect():
    if not DB_PATH.is_file():
        raise FileNotFoundError(
            f"Database not found: {DB_PATH}"
        )

    db = sqlite3.connect(DB_PATH, timeout=10)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


def columns(db, table):
    return db.execute(
        f'PRAGMA table_info("{table}")'
    ).fetchall()


# FORM SECURITY

@app.before_request
def security():
    if "csrf" not in session:
        session["csrf"] = secrets.token_hex(32)

    if request.method == "POST":
        token = request.form.get("csrf", "")

        if not secrets.compare_digest(
            session["csrf"], token
        ):
            abort(400)


# WEBSITE DESIGN

HTML = """
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport"
      content="width=device-width, initial-scale=1">
<title>Library Management System</title>

<style>

* {
    box-sizing: border-box;
}

body {
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f1f5f9;
    color: #1e293b;
}

.sidebar {
    width: 235px;
    height: 100vh;
    background: #142d49;
    color: white;
    position: fixed;
    padding: 22px;
}

.sidebar h2 {
    margin-bottom: 5px;
}

.sidebar a {
    display: block;
    color: white;
    text-decoration: none;
    padding: 14px;
    margin: 8px 0;
    border-radius: 6px;
}

.sidebar a:hover {
    background: #345779;
}

.main {
    margin-left: 235px;
    padding: 30px;
}

.header {
    background: white;
    padding: 22px;
    border-radius: 10px;
    margin-bottom: 25px;
}

.cards {
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(180px, 1fr));
    gap: 20px;
}

.card {
    background: white;
    padding: 22px;
    border-radius: 10px;
    border-top: 4px solid #2563eb;
    box-shadow: 0 3px 10px #00000010;
}

.card h1 {
    font-size: 38px;
    color: #142d49;
}

.panel {
    background: white;
    padding: 25px;
    border-radius: 10px;
    margin-top: 20px;
    overflow-x: auto;
}

table {
    width: 100%;
    border-collapse: collapse;
    margin-top: 20px;
}

th {
    background: #142d49;
    color: white;
}

th, td {
    text-align: left;
    padding: 13px;
    border-bottom: 1px solid #ddd;
    white-space: nowrap;
}

tr:hover {
    background: #f1f5f9;
}

button, .btn {
    border: none;
    padding: 10px 15px;
    background: #2563eb;
    color: white;
    border-radius: 5px;
    text-decoration: none;
    cursor: pointer;
    display: inline-block;
    font-size: 14px;
}

.add {
    background: #15803d;
}

.edit {
    background: #d97706;
}

.delete {
    background: #dc2626;
}

input {
    padding: 12px;
    border: 1px solid #cbd5e1;
    border-radius: 5px;
}

.field {
    margin-bottom: 18px;
}

.field input {
    width: 100%;
    margin-top: 8px;
}

.message {
    background: #e2e8f0;
    padding: 15px;
    margin-bottom: 15px;
    border-radius: 5px;
}

.error {
    background: #fee2e2;
    color: #991b1b;
    padding: 20px;
    border-radius: 8px;
    overflow-wrap: anywhere;
}

footer {
    text-align: center;
    color: #64748b;
    margin-top: 40px;
}

@media(max-width: 700px) {
    .sidebar {
        position: relative;
        width: 100%;
        height: auto;
    }

    .main {
        margin-left: 0;
        padding: 15px;
    }
}

</style>
</head>

<body>

<div class="sidebar">

<h2>LaGuardia Library</h2>
<p>Management System</p>
<hr>

<a href="/">Dashboard</a>

{% for name in tables %}
<a href="{{ url_for('view_table', table=name) }}">
    {{ name }}
</a>
{% endfor %}

<a href="/diagnostics">Database Status</a>

</div>

<div class="main">

<div class="header">
    <h1>{{ heading }}</h1>
    <p>Library Database Management System</p>
</div>

{% for message in get_flashed_messages() %}
<div class="message">{{ message }}</div>
{% endfor %}


{% if page == "error" %}

<div class="error">
    <h2>Database Error</h2>
    <p>{{ error }}</p>
    <p>Expected database location:</p>
    <p>{{ database_path }}</p>
    <a class="btn" href="/diagnostics">
        Check Database
    </a>
</div>


{% elif page == "diagnostics" %}

<div class="panel">
    <h2>Database Connection Status</h2>

    <p><b>Database path:</b> {{ database_path }}</p>
    <p><b>File exists:</b> {{ exists }}</p>
    <p><b>Connection:</b> {{ status }}</p>
    <p><b>Tables found:</b> {{ found }}</p>
    <p><b>Missing tables:</b> {{ missing }}</p>
    <p><b>Integrity check:</b> {{ integrity }}</p>
    <p><b>Foreign key violations:</b> {{ violations }}</p>

    <a class="btn" href="/">Dashboard</a>
</div>


{% elif page == "dashboard" %}

<div class="cards">

{% for name, count in counts.items() %}
<div class="card">
    <h3>{{ name }}</h3>
    <h1>{{ count }}</h1>

    <a class="btn"
       href="{{ url_for('view_table', table=name) }}">
       Manage
    </a>
</div>
{% endfor %}

<div class="card">
    <h3>Total Records</h3>
    <h1>{{ total }}</h1>
</div>

<div class="card">
    <h3>Total Book Copies</h3>
    <h1>{{ copies }}</h1>
</div>

<div class="card">
    <h3>Active Loans</h3>
    <h1>{{ active }}</h1>
</div>

<div class="card">
    <h3>Unpaid Fines</h3>
    <h1>${{ "%.2f"|format(unpaid) }}</h1>
</div>

</div>

<div class="panel">
    <h2>Welcome to the Library Dashboard</h2>
    <p>Manage all library records from one place.</p>
    <p>Changes are saved directly to your SQLite database.</p>
</div>


{% elif page == "table" %}

<div class="panel">

<a class="btn add"
   href="{{ url_for('add_record', table=table) }}">
   + Add New Record
</a>

<br><br>

<form method="GET">

<input type="text"
       name="q"
       value="{{ search }}"
       placeholder="Search records...">

<button type="submit">Search</button>

<a class="btn"
   href="{{ url_for('view_table', table=table) }}">
   Reset
</a>

</form>

<p>Total matching records: {{ rows|length }}</p>

<table>

<tr>
{% for col in cols %}
<th>{{ col.replace('_', ' ').title() }}</th>
{% endfor %}
<th>Actions</th>
</tr>

{% for row in rows %}
<tr>

{% for col in cols %}
<td>{{ row[col] if row[col] is not none else '' }}</td>
{% endfor %}

<td>

<a class="btn edit"
   href="{{ url_for('edit_record',
                    table=table,
                    record_id=row[pk]) }}">
   Edit
</a>

<form method="POST"
      action="{{ url_for('delete_record',
                         table=table,
                         record_id=row[pk]) }}"
      style="display:inline"
      onsubmit="return confirm('Delete this record?')">

<input type="hidden"
       name="csrf"
       value="{{ session['csrf'] }}">

<button class="delete" type="submit">
    Delete
</button>

</form>

</td>
</tr>
{% endfor %}

</table>
</div>


{% elif page == "form" %}

<div class="panel">

<form method="POST">

<input type="hidden"
       name="csrf"
       value="{{ session['csrf'] }}">

{% for field in fields %}

<div class="field">

<label>
{{ field['name'].replace('_', ' ').title() }}
</label>

<input
    name="{{ field['name'] }}"

    type="{% if field['name'] == 'email' %}email{% elif 'DATE' in field['type'].upper() %}date{% elif 'INT' in field['type'].upper() or 'DECIMAL' in field['type'].upper() %}number{% else %}text{% endif %}"

    {% if 'DECIMAL' in field['type'].upper() %}
    step="0.01"
    {% endif %}

    value="{{ values.get(field['name'], '') if values.get(field['name']) is not none else '' }}"

    {% if field['notnull'] %}required{% endif %}
>

</div>

{% endfor %}

<button class="add" type="submit">
    Save Record
</button>

<a class="btn"
   href="{{ url_for('view_table', table=table) }}">
   Cancel
</a>

</form>
</div>

{% endif %}

<footer>
Library Management System | Database Project
</footer>

</div>
</body>
</html>
"""


# RENDER WEBSITE

def render(page, heading, **data):
    return render_template_string(
        HTML,
        page=page,
        heading=heading,
        tables=TABLES,
        **data
    )


# ERROR HANDLING

@app.errorhandler(FileNotFoundError)
@app.errorhandler(sqlite3.Error)
def database_error(error):
    return render(
        "error",
        "Database Connection Error",
        error=str(error),
        database_path=str(DB_PATH)
    ), 500


# DATABASE DIAGNOSTICS

@app.route("/diagnostics")
def diagnostics():

    found = []
    status = "Not connected"
    integrity = "Not checked"
    violations = "Not checked"

    if DB_PATH.is_file():

        try:
            db = connect()

            try:
                found = [
                    row[0] for row in db.execute(
                        "SELECT name FROM sqlite_master "
                        "WHERE type='table'"
                    ).fetchall()
                ]

                status = "Connected successfully"

                integrity = ", ".join(
                    str(row[0]) for row in db.execute(
                        "PRAGMA integrity_check"
                    ).fetchall()
                )

                violations = len(
                    db.execute(
                        "PRAGMA foreign_key_check"
                    ).fetchall()
                )

            finally:
                db.close()

        except sqlite3.Error as error:
            status = str(error)

    missing = [
        name for name in TABLES
        if name.lower() not in
        [item.lower() for item in found]
    ]

    return render(
        "diagnostics",
        "Database Status",
        database_path=str(DB_PATH),
        exists=DB_PATH.is_file(),
        status=status,
        found=", ".join(found) or "None",
        missing=", ".join(missing) or "None",
        integrity=integrity,
        violations=violations
    )


# MAIN DASHBOARD

@app.route("/")
def dashboard():

    db = connect()

    try:
        counts = {}

        for table in TABLES:
            counts[table] = db.execute(
                f'SELECT COUNT(*) FROM "{table}"'
            ).fetchone()[0]

        copies = db.execute(
            "SELECT COALESCE(SUM(total_copies), 0) "
            "FROM Books"
        ).fetchone()[0]

        active = db.execute(
            "SELECT COUNT(*) FROM Loans "
            "WHERE return_date IS NULL"
        ).fetchone()[0]

        unpaid = db.execute(
            "SELECT COALESCE(SUM(fine_amount), 0) "
            "FROM Fines WHERE payment_date IS NULL"
        ).fetchone()[0]

        return render(
            "dashboard",
            "Dashboard",
            counts=counts,
            total=sum(counts.values()),
            copies=copies,
            active=active,
            unpaid=float(unpaid)
        )

    finally:
        db.close()


# VIEW AND SEARCH

@app.route("/table/<table>")
def view_table(table):

    if table not in TABLES:
        abort(404)

    db = connect()

    try:
        cols = [
            col["name"]
            for col in columns(db, table)
        ]

        search = request.args.get("q", "").strip()

        if search:

            conditions = " OR ".join(
                f'CAST("{col}" AS TEXT) LIKE ?'
                for col in cols
            )

            rows = db.execute(
                f'SELECT * FROM "{table}" '
                f'WHERE {conditions}',
                [f"%{search}%"] * len(cols)
            ).fetchall()

        else:
            rows = db.execute(
                f'SELECT * FROM "{table}"'
            ).fetchall()

        return render(
            "table",
            f"Manage {table}",
            table=table,
            cols=cols,
            rows=rows,
            pk=TABLES[table],
            search=search
        )

    finally:
        db.close()


# ADD RECORD

@app.route("/add/<table>", methods=["GET", "POST"])
def add_record(table):

    if table not in TABLES:
        abort(404)

    db = connect()

    try:
        fields = [
            col for col in columns(db, table)
            if col["name"] != TABLES[table]
        ]

        values = {}

        if request.method == "POST":

            names = [field["name"] for field in fields]

            values = {
                name: request.form.get(
                    name, ""
                ).strip() or None
                for name in names
            }

            col_sql = ", ".join(
                f'"{name}"' for name in names
            )

            placeholders = ", ".join(
                "?" for name in names
            )

            try:
                db.execute(
                    f'INSERT INTO "{table}" ({col_sql}) '
                    f'VALUES ({placeholders})',
                    list(values.values())
                )

                db.commit()
                flash("Record added successfully.")

                return redirect(
                    url_for("view_table", table=table)
                )

            except sqlite3.Error as error:
                db.rollback()
                flash(f"Unable to add record: {error}")

        return render(
            "form",
            f"Add Record - {table}",
            table=table,
            fields=fields,
            values=values
        )

    finally:
        db.close()


# EDIT RECORD

@app.route(
    "/edit/<table>/<int:record_id>",
    methods=["GET", "POST"]
)
def edit_record(table, record_id):

    if table not in TABLES:
        abort(404)

    db = connect()
    pk = TABLES[table]

    try:
        record = db.execute(
            f'SELECT * FROM "{table}" WHERE "{pk}" = ?',
            (record_id,)
        ).fetchone()

        if record is None:
            abort(404)

        fields = [
            col for col in columns(db, table)
            if col["name"] != pk
        ]

        values = dict(record)

        if request.method == "POST":

            names = [field["name"] for field in fields]

            values = {
                name: request.form.get(
                    name, ""
                ).strip() or None
                for name in names
            }

            assignments = ", ".join(
                f'"{name}" = ?' for name in names
            )

            try:
                db.execute(
                    f'UPDATE "{table}" SET {assignments} '
                    f'WHERE "{pk}" = ?',
                    list(values.values()) + [record_id]
                )

                db.commit()
                flash("Record updated successfully.")

                return redirect(
                    url_for("view_table", table=table)
                )

            except sqlite3.Error as error:
                db.rollback()
                flash(f"Unable to update record: {error}")

        return render(
            "form",
            f"Edit Record - {table}",
            table=table,
            fields=fields,
            values=values
        )

    finally:
        db.close()


# DELETE RECORD

@app.route(
    "/delete/<table>/<int:record_id>",
    methods=["POST"]
)
def delete_record(table, record_id):

    if table not in TABLES:
        abort(404)

    db = connect()
    pk = TABLES[table]

    try:
        result = db.execute(
            f'DELETE FROM "{table}" WHERE "{pk}" = ?',
            (record_id,)
        )

        db.commit()

        if result.rowcount:
            flash("Record deleted successfully.")
        else:
            flash("Record not found.")

    except sqlite3.IntegrityError:
        db.rollback()

        flash(
            "Cannot delete this record because "
            "other records depend on it."
        )

    except sqlite3.Error as error:
        db.rollback()
        flash(f"Database error: {error}")

    finally:
        db.close()

    return redirect(
        url_for("view_table", table=table)
    )


# START APPLICATION

if __name__ == "__main__":

    print("Database location:", DB_PATH)
    print("Database exists:", DB_PATH.is_file())

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=False
    )
