import json
import os
import re
import secrets
import sqlite3
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from flask import Flask, current_app, g, jsonify, render_template, request, session
from dotenv import load_dotenv
from werkzeug.security import check_password_hash, generate_password_hash


load_dotenv()


COURSES = [
    {
        "slug": "python",
        "name": "Python foundations",
        "tag": "POPULAR",
        "description": "Build confidence with variables, loops, and functions.",
        "icon": "Py",
        "color": "violet",
        "lessons": [
            {"slug": "variables", "title": "Variables & values", "time": "8 min"},
            {"slug": "conditionals", "title": "Making decisions", "time": "10 min"},
            {"slug": "loops", "title": "Loops & repetition", "time": "12 min"},
            {"slug": "functions", "title": "Reusable functions", "time": "12 min"},
        ],
    },
    {
        "slug": "javascript",
        "name": "JavaScript essentials",
        "tag": "WEB",
        "description": "Make web pages interactive, one idea at a time.",
        "icon": "JS",
        "color": "amber",
        "lessons": [
            {"slug": "values", "title": "Values & variables", "time": "8 min"},
            {"slug": "arrays", "title": "Working with arrays", "time": "10 min"},
            {"slug": "functions", "title": "Functions & scope", "time": "12 min"},
            {"slug": "dom", "title": "The page and the DOM", "time": "14 min"},
        ],
    },
    {
        "slug": "html-css",
        "name": "HTML & CSS",
        "tag": "DESIGN",
        "description": "Turn a blank page into something worth sharing.",
        "icon": "</>",
        "color": "teal",
        "lessons": [
            {"slug": "html-structure", "title": "Structure with HTML", "time": "8 min"},
            {"slug": "css-selectors", "title": "CSS selectors", "time": "10 min"},
            {"slug": "layout", "title": "Layouts that flex", "time": "12 min"},
            {"slug": "responsive", "title": "Responsive design", "time": "14 min"},
        ],
    },
    {
        "slug": "java",
        "name": "Java fundamentals",
        "tag": "OBJECTS",
        "description": "Learn classes, objects, collections, and strong type basics.",
        "icon": "JV",
        "color": "violet",
        "lessons": [
            {"slug": "syntax", "title": "Java syntax & types", "time": "10 min"},
            {"slug": "classes", "title": "Classes & objects", "time": "14 min"},
            {"slug": "collections", "title": "Lists & collections", "time": "12 min"},
            {"slug": "methods", "title": "Methods & parameters", "time": "12 min"},
        ],
    },
    {
        "slug": "cpp",
        "name": "C++ fundamentals",
        "tag": "SYSTEMS",
        "description": "Understand types, memory, functions, and C++ basics.",
        "icon": "C++",
        "color": "amber",
        "lessons": [
            {"slug": "types", "title": "Types & variables", "time": "10 min"},
            {"slug": "control-flow", "title": "Decisions & loops", "time": "12 min"},
            {"slug": "functions", "title": "Functions & references", "time": "14 min"},
            {"slug": "vectors", "title": "Working with vectors", "time": "12 min"},
        ],
    },
    {
        "slug": "sql",
        "name": "SQL & databases",
        "tag": "DATA",
        "description": "Query, filter, join, and organize data with SQL.",
        "icon": "DB",
        "color": "teal",
        "lessons": [
            {"slug": "select", "title": "Selecting data", "time": "8 min"},
            {"slug": "filtering", "title": "Filtering with WHERE", "time": "10 min"},
            {"slug": "sorting", "title": "Sorting & limiting", "time": "10 min"},
            {"slug": "joins", "title": "Joining tables", "time": "14 min"},
        ],
    },
    {
        "slug": "go",
        "name": "Go foundations",
        "tag": "BACKEND",
        "description": "Build fast, simple programs with Go variables and functions.",
        "icon": "Go",
        "color": "teal",
        "lessons": [
            {"slug": "variables", "title": "Variables & types", "time": "8 min"},
            {"slug": "control-flow", "title": "If statements & loops", "time": "12 min"},
            {"slug": "functions", "title": "Functions & returns", "time": "12 min"},
            {"slug": "slices", "title": "Working with slices", "time": "12 min"},
        ],
    },
    {
        "slug": "rust",
        "name": "Rust foundations",
        "tag": "SAFE SYSTEMS",
        "description": "Learn ownership, borrowing, types, and safe Rust basics.",
        "icon": "Rs",
        "color": "amber",
        "lessons": [
            {"slug": "variables", "title": "Variables & mutability", "time": "10 min"},
            {"slug": "control-flow", "title": "Decisions & loops", "time": "12 min"},
            {"slug": "functions", "title": "Functions & results", "time": "12 min"},
            {"slug": "ownership", "title": "Ownership basics", "time": "14 min"},
        ],
    },
    {
        "slug": "ruby",
        "name": "Ruby foundations",
        "tag": "READABLE",
        "description": "Write expressive programs with Ruby methods and collections.",
        "icon": "Rb",
        "color": "violet",
        "lessons": [
            {"slug": "values", "title": "Values & variables", "time": "8 min"},
            {"slug": "control-flow", "title": "Conditions & loops", "time": "12 min"},
            {"slug": "methods", "title": "Methods & blocks", "time": "12 min"},
            {"slug": "arrays", "title": "Working with arrays", "time": "10 min"},
        ],
    },
]

LESSON_CONTENT = {
    ("python", "variables"): {
        "explanation": "A variable gives a useful name to a value. Use = to assign a value; the name can then be used anywhere later in the program.",
        "code": 'student = "Mina"\nscore = 8\nprint(student, score)',
        "exercise": "Create a variable called favorite_language and give it a language you want to learn.",
    },
    ("python", "conditionals"): {
        "explanation": "An if statement runs code only when its condition is true. An else branch handles the other case. Indentation marks which statements belong to each branch.",
        "code": 'score = 8\nif score >= 5:\n    print("Keep going!")\nelse:\n    print("Try again")',
        "exercise": "Change the score and predict which message will print before you run the code.",
    },
    ("python", "loops"): {
        "explanation": "A for loop visits each item in a sequence. The indented body runs once for every item.",
        "code": 'for color in ["blue", "green", "gold"]:\n    print(color)',
        "exercise": "Make a list of three favorite foods and use a loop to print each one.",
    },
    ("python", "functions"): {
        "explanation": "A function packages steps under a name. Parameters are inputs, and return sends a result back to the code that called it.",
        "code": 'def double(number):\n    return number * 2\n\nprint(double(4))',
        "exercise": "Write a function named add_one that returns its number input plus one.",
    },
    ("javascript", "values"): {
        "explanation": "Use const for a value that will not be reassigned, and let when its binding needs to change. Strings, numbers, and booleans are common value types.",
        "code": 'const learner = "Mina";\nlet lessonsDone = 0;\nlessonsDone = lessonsDone + 1;\nconsole.log(learner, lessonsDone);',
        "exercise": "Create a const for your name and a let for the number of things you learned today.",
    },
    ("javascript", "arrays"): {
        "explanation": "An array stores an ordered collection. Indexes start at zero, and push adds an item to the end.",
        "code": 'const colors = ["blue", "green"];\ncolors.push("gold");\nconsole.log(colors[0]);',
        "exercise": "Create an array of three favorite songs and log the second one.",
    },
    ("javascript", "functions"): {
        "explanation": "A function can accept parameters and return a value. Calling it runs its body with the values you passed in.",
        "code": 'function double(number) {\n  return number * 2;\n}\nconsole.log(double(4));',
        "exercise": "Write a function called addOne that returns its number input plus one.",
    },
    ("javascript", "dom"): {
        "explanation": "The DOM is the browser's object representation of a web page. JavaScript can select an element and update its text.",
        "code": 'const heading = document.querySelector("h1");\nheading.textContent = "Hello, learner!";',
        "exercise": "Add an h1 to a test HTML page, then change its text with querySelector.",
    },
    ("html-css", "html-structure"): {
        "explanation": "HTML gives content meaning and structure. Elements usually have an opening tag, content, and a closing tag.",
        "code": '<main>\n  <h1>My first page</h1>\n  <p>A little progress every day.</p>\n</main>',
        "exercise": "Add a heading, a paragraph, and a link to a page about something you enjoy.",
    },
    ("html-css", "css-selectors"): {
        "explanation": "CSS selectors choose which HTML elements to style. A class selector starts with a dot and can be reused on many elements.",
        "code": '.note {\n  color: rebeccapurple;\n  font-size: 1.2rem;\n}',
        "exercise": "Give a paragraph the class note, then change its color and font size.",
    },
    ("html-css", "layout"): {
        "explanation": "Flexbox helps arrange items along a row or column. Use display: flex on the parent, then gap to space its children.",
        "code": '.cards {\n  display: flex;\n  gap: 1rem;\n  flex-wrap: wrap;\n}',
        "exercise": "Put three cards inside a container and use Flexbox to arrange them with even spacing.",
    },
    ("html-css", "responsive"): {
        "explanation": "A media query applies styles only when a condition, such as a minimum screen width, is true.",
        "code": '.card { padding: 1rem; }\n\n@media (min-width: 700px) {\n  .card { padding: 2rem; }\n}',
        "exercise": "Use your browser's mobile view to check a page, then adjust one style for narrow screens.",
    },
    ("java", "syntax"): {
        "explanation": "Java uses typed variables and a semicolon to end statements. Every Java program needs a class and a main method to start.",
        "code": 'public class Hello {\n  public static void main(String[] args) {\n    int score = 10;\n    String name = "Mina";\n    System.out.println(name + " scored " + score);\n  }\n}',
        "exercise": "Create a String variable for a hobby and an int variable for a score, then print both.",
    },
    ("java", "classes"): {
        "explanation": "A class describes an object's fields and behavior. A constructor initializes a new object, and methods describe what it can do.",
        "code": 'class Learner {\n  String name;\n\n  Learner(String name) {\n    this.name = name;\n  }\n\n  void sayHello() {\n    System.out.println("Hello, " + name);\n  }\n}',
        "exercise": "Design a Learner class with a name and a method that prints a welcome message.",
    },
    ("java", "collections"): {
        "explanation": "ArrayList stores an ordered collection that can grow or shrink. Add items with add and read them with get.",
        "code": 'import java.util.ArrayList;\n\nArrayList<String> colors = new ArrayList<>();\ncolors.add("blue");\ncolors.add("green");\nSystem.out.println(colors.get(0));',
        "exercise": "Create an ArrayList of three foods and print the third item.",
    },
    ("java", "methods"): {
        "explanation": "A Java method declares a return type, accepts typed parameters, and can return a value with return.",
        "code": 'static int doubleValue(int number) {\n  return number * 2;\n}\n\nSystem.out.println(doubleValue(4));',
        "exercise": "Write an addOne method that accepts an int and returns the value plus one.",
    },
    ("cpp", "types"): {
        "explanation": "C++ variables have explicit types. std::cout sends text and values to standard output.",
        "code": '#include <iostream>\n#include <string>\n\nint main() {\n  std::string name = "Mina";\n  int score = 10;\n  std::cout << name << " scored " << score;\n}',
        "exercise": "Declare a string for your name and an int for the number of lessons completed.",
    },
    ("cpp", "control-flow"): {
        "explanation": "C++ uses if, else, and for to control which statements run and how many times a block repeats.",
        "code": 'for (int i = 1; i <= 3; ++i) {\n  if (i % 2 == 1) {\n    std::cout << i << "\\n";\n  }\n}',
        "exercise": "Write a loop that prints every number from 1 through 5.",
    },
    ("cpp", "functions"): {
        "explanation": "A C++ function has a return type and typed parameters. A reference parameter uses & and lets the function modify the original value.",
        "code": 'int addOne(int number) {\n  return number + 1;\n}\n\nstd::cout << addOne(4);',
        "exercise": "Write a function called square that takes an int and returns its square.",
    },
    ("cpp", "vectors"): {
        "explanation": "std::vector stores a resizable sequence of values. push_back adds an item to the end.",
        "code": '#include <vector>\n\nstd::vector<int> scores = {8, 10};\nscores.push_back(12);\nstd::cout << scores[0];',
        "exercise": "Create a vector of three favorite numbers and print the middle one.",
    },
    ("sql", "select"): {
        "explanation": "SELECT chooses the columns to return, and FROM names the table containing those columns.",
        "code": 'SELECT name, score\nFROM learners;',
        "exercise": "Write a query that selects title and author from a books table.",
    },
    ("sql", "filtering"): {
        "explanation": "WHERE filters rows before they are returned. Comparison operators such as =, <, and >= test each row.",
        "code": 'SELECT name\nFROM learners\nWHERE score >= 8;',
        "exercise": "Filter a products table to return only items with a price below 20.",
    },
    ("sql", "sorting"): {
        "explanation": "ORDER BY sorts returned rows. DESC asks for descending order, while LIMIT restricts how many rows come back.",
        "code": 'SELECT name, score\nFROM learners\nORDER BY score DESC\nLIMIT 5;',
        "exercise": "Select the newest five posts using a created_at column.",
    },
    ("sql", "joins"): {
        "explanation": "A JOIN combines rows from related tables. The ON clause defines the columns that connect them.",
        "code": 'SELECT learners.name, courses.title\nFROM learners\nJOIN enrollments ON learners.id = enrollments.learner_id\nJOIN courses ON courses.id = enrollments.course_id;',
        "exercise": "Join customers to orders with customer_id and identify the columns you would select.",
    },
    ("go", "variables"): {
        "explanation": "Go variables have a name and a type. Use := in a function to declare a variable and infer its type.",
        "code": 'name := "Mina"\nscore := 10\nfmt.Println(name, score)',
        "exercise": "Declare a string for your favorite language and an integer for your lesson count.",
    },
    ("go", "control-flow"): {
        "explanation": "Go uses if for decisions and for for all kinds of loops. Its loop syntax has initialization, condition, and post steps.",
        "code": 'for i := 1; i <= 3; i++ {\n    fmt.Println(i)\n}',
        "exercise": "Write a loop that prints the numbers from 1 through 5.",
    },
    ("go", "functions"): {
        "explanation": "A Go function declares typed parameters and a return type. return sends a value back to the caller.",
        "code": 'func double(number int) int {\n    return number * 2\n}\n\nfmt.Println(double(4))',
        "exercise": "Write a Go function named addOne that adds one to an integer.",
    },
    ("go", "slices"): {
        "explanation": "A slice is a flexible sequence of elements. append adds a value while indexing reads an element.",
        "code": 'colors := []string{"blue", "green"}\ncolors = append(colors, "gold")\nfmt.Println(colors[0])',
        "exercise": "Create a slice of three foods and print the second item.",
    },
    ("rust", "variables"): {
        "explanation": "Rust variables are immutable by default. Add mut when a variable needs to change.",
        "code": 'let name = "Mina";\nlet mut score = 8;\nscore += 1;\nprintln!("{name} scored {score}");',
        "exercise": "Create a mutable score, increase it, and print the final value.",
    },
    ("rust", "control-flow"): {
        "explanation": "Rust uses if expressions and loops. A loop repeats until you call break.",
        "code": 'for number in 1..=3 {\n    println!("{number}");\n}',
        "exercise": "Write a loop that prints every number from 1 through 5.",
    },
    ("rust", "functions"): {
        "explanation": "A Rust function declares parameter types and a return type. The final expression can be the returned value.",
        "code": 'fn double(number: i32) -> i32 {\n    number * 2\n}\n\nprintln!("{}", double(4));',
        "exercise": "Write a function named add_one that takes an i32 and returns it plus one.",
    },
    ("rust", "ownership"): {
        "explanation": "Ownership controls who is responsible for a value. Passing a String by value moves ownership unless it is borrowed.",
        "code": 'fn print_name(name: &String) {\n    println!("{name}");\n}\nlet name = String::from("Mina");\nprint_name(&name);',
        "exercise": "Create a String and pass it to a function by borrowing it with &.",
    },
    ("ruby", "values"): {
        "explanation": "Ruby is dynamically typed: variables do not need an explicit type. Strings use quotes and numbers use numeric literals.",
        "code": 'name = "Mina"\nscore = 10\nputs "#{name} scored #{score}"',
        "exercise": "Create a variable for your name and a variable for the number of lessons completed.",
    },
    ("ruby", "control-flow"): {
        "explanation": "Ruby uses if and unless for decisions. times repeats a block a given number of times.",
        "code": '3.times do |number|\n  puts number + 1\nend',
        "exercise": "Print the numbers from 1 through 5 using a Ruby loop.",
    },
    ("ruby", "methods"): {
        "explanation": "Ruby methods use def and end. The result of the last evaluated expression is returned automatically.",
        "code": 'def double(number)\n  number * 2\nend\n\nputs double(4)',
        "exercise": "Write a Ruby method named add_one that returns its argument plus one.",
    },
    ("ruby", "arrays"): {
        "explanation": "A Ruby array keeps an ordered collection. << appends an item and [] reads values by index.",
        "code": 'colors = ["blue", "green"]\ncolors << "gold"\nputs colors[0]',
        "exercise": "Create an array of three favorite songs and print the second item.",
    },
}

SCHEMA = """
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password_hash TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS conversations (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    title TEXT NOT NULL,
    created_at TEXT NOT NULL,
    updated_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS messages (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    conversation_id INTEGER NOT NULL REFERENCES conversations(id) ON DELETE CASCADE,
    role TEXT NOT NULL CHECK(role IN ('user', 'assistant')),
    content TEXT NOT NULL,
    created_at TEXT NOT NULL
);
CREATE TABLE IF NOT EXISTS user_progress (
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    course_slug TEXT NOT NULL,
    lesson_slug TEXT NOT NULL,
    completed_at TEXT NOT NULL,
    PRIMARY KEY (user_id, course_slug, lesson_slug)
);
CREATE INDEX IF NOT EXISTS conversations_user_updated
    ON conversations(user_id, updated_at DESC);
CREATE INDEX IF NOT EXISTS messages_conversation_created
    ON messages(conversation_id, created_at);
"""

SYSTEM_PROMPT = (
    "You are a warm, practical coding tutor. Adapt to a beginner, ask one focused "
    "question when useful, explain the why before adding jargon, and use short "
    "runnable examples. Do not just give away exercise answers: offer a hint first "
    "unless the learner asks for a full solution. Format code using Markdown."
)


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def get_db():
    if "db" not in g:
        db_path = Path(current_app.config["DATABASE_PATH"])
        db_path.parent.mkdir(parents=True, exist_ok=True)
        g.db = sqlite3.connect(db_path)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


def current_app_config_path():
    return os.environ.get(
        "DATABASE_PATH", str(Path(__file__).with_name("coding_tutor.db"))
    )


def close_db(_error=None):
    db = g.pop("db", None)
    if db is not None:
        db.close()


def require_csrf():
    token = session.get("csrf_token")
    supplied = request.headers.get("X-CSRF-Token", "")
    if not token or not secrets.compare_digest(token, supplied):
        return jsonify({"error": "Your session expired. Refresh the page and try again."}), 403
    return None


def current_user():
    user_id = session.get("user_id")
    if not user_id:
        return None
    return get_db().execute(
        "SELECT id, name, email FROM users WHERE id = ?", (user_id,)
    ).fetchone()


def ensure_guest_user():
    user = current_user()
    if user:
        return user

    db = get_db()
    guest_id = secrets.token_urlsafe(18)
    guest_email = f"guest-{guest_id}@littleloop.local"
    cursor = db.execute(
        "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
        ("Learner", guest_email, generate_password_hash(secrets.token_urlsafe(32)), utc_now()),
    )
    db.commit()
    session["user_id"] = cursor.lastrowid
    session["csrf_token"] = secrets.token_urlsafe(32)
    return db.execute(
        "SELECT id, name, email FROM users WHERE id = ?", (cursor.lastrowid,)
    ).fetchone()


def login_required():
    user = current_user()
    if user is None:
        return None, (jsonify({"error": "Please sign in to continue."}), 401)
    return user, None


def local_tutor_reply(message):
    text = message.lower()
    if any(word in text for word in ("loop", "iterate", "iteration", "for each")):
        return (
            "A loop repeats a block of code for each item, or while a condition is true. "
            "For example, in Python:\n\n```python\nfor number in [1, 2, 3]:\n"
            "    print(number)\n```\n\nThis prints each number once. What would you like "
            "the loop to do? Try describing the steps in plain English first."
        )
    if any(word in text for word in ("function", "def ", "method")):
        return (
            "A function is a reusable recipe: it can take inputs, do a task, and return "
            "a result. In Python:\n\n```python\ndef greet(name):\n"
            "    return f\"Hello, {name}!\"\n```\n\nCalling `greet(\"Sam\")` returns "
            "`Hello, Sam!`. What part would you like to unpack: the input, the body, or "
            "the `return`?"
        )
    if any(word in text for word in ("variable", "assign", "assignment")):
        return (
            "A variable is a name you give a value so you can use it later. In Python, "
            "`score = 10` stores the number 10 under the name `score`. Try changing the "
            "value, then use `print(score)` to see what happens. What are you building?"
        )
    if any(word in text for word in ("error", "bug", "debug", "traceback")):
        return (
            "Let's debug it together. Read the *last line* of the error first; it usually "
            "names the problem. Then check the line number and the few lines just above "
            "it. Paste the error and the smallest relevant code snippet, and I can help "
            "you reason through it."
        )
    if any(word in text for word in ("array", "list", "index")):
        return (
            "A list (called an array in some languages) keeps several values in order. "
            "For example, `colors = [\"blue\", \"green\"]` stores two strings. In Python, "
            "`colors[0]` accesses the first item because indexing starts at zero. What "
            "would you like to do with your list?"
        )
    return (
        "I'm in local demo mode, so I can help with beginner topics like variables, "
        "loops, functions, lists, and debugging. Try asking about one of those, or add "
        "a Gemini API key to `.env` to enable open-ended AI tutoring. What are you "
        "working on right now?"
    )


def generate_tutor_reply(history, message):
    api_key = os.environ.get("GEMINI_API_KEY", "").strip()
    if not api_key:
        return local_tutor_reply(message)

    model = os.environ.get("GEMINI_MODEL", "gemini-2.5-flash")
    url = (
        "https://generativelanguage.googleapis.com/v1beta/models/"
        + urllib.parse.quote(model, safe="")
        + ":generateContent?key="
        + urllib.parse.quote(api_key, safe="")
    )
    contents = [
        {"role": "model" if item["role"] == "assistant" else "user",
         "parts": [{"text": item["content"]}]}
        for item in history
    ]
    contents.append({"role": "user", "parts": [{"text": message}]})
    payload = {
        "system_instruction": {"parts": [{"text": SYSTEM_PROMPT}]},
        "contents": contents,
        "generationConfig": {"temperature": 0.6, "maxOutputTokens": 1200},
    }
    data = json.dumps(payload).encode("utf-8")
    req = urllib.request.Request(
        url, data=data, headers={"Content-Type": "application/json"}, method="POST"
    )
    try:
        with urllib.request.urlopen(req, timeout=30) as response:
            result = json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        try:
            response_error = json.loads(error.read().decode("utf-8")).get("error", {})
            message = response_error.get("message") if isinstance(response_error, dict) else None
        except (UnicodeDecodeError, ValueError):
            message = None
        raise RuntimeError(
            message or f"The AI provider returned HTTP {error.code}. Check your API key, model, and quota."
        ) from error
    except (urllib.error.URLError, TimeoutError) as error:
        raise RuntimeError("The AI tutor couldn't connect. Please try again shortly.") from error
    except (ValueError, KeyError) as error:
        raise RuntimeError("The AI tutor returned an unreadable response.") from error

    try:
        return "".join(part["text"] for part in result["candidates"][0]["content"]["parts"])
    except (AttributeError, KeyError, IndexError, TypeError) as error:
        response_error = result.get("error", {})
        message = (
            response_error.get("message", "The AI tutor couldn't answer that.")
            if isinstance(response_error, dict)
            else "The AI tutor couldn't answer that."
        )
        raise RuntimeError(message) from error


def create_app(test_config=None):
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY") or secrets.token_hex(32),
        DATABASE_PATH=current_app_config_path(),
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=os.environ.get("COOKIE_SECURE", "").lower() == "true",
        MAX_CONTENT_LENGTH=64 * 1024,
    )
    if test_config:
        app.config.update(test_config)

    database_path = Path(app.config["DATABASE_PATH"])
    database_path.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(database_path)
    try:
        db.executescript(SCHEMA)
    finally:
        db.close()

    @app.before_request
    def initialize_request():
        if not session.get("csrf_token"):
            session["csrf_token"] = secrets.token_urlsafe(32)

    app.teardown_appcontext(close_db)

    @app.get("/")
    def index():
        return render_template("index.html")

    @app.get("/api/me")
    def me():
        user = ensure_guest_user()
        return jsonify({
            "user": dict(user) if user else None,
            "csrf_token": session["csrf_token"],
            "ai_enabled": bool(os.environ.get("GEMINI_API_KEY", "").strip()),
            "courses": COURSES,
        })

    @app.post("/api/register")
    def register():
        csrf_error = require_csrf()
        if csrf_error:
            return csrf_error
        data = request.get_json(silent=True) or {}
        name = str(data.get("name", "")).strip()
        email = str(data.get("email", "")).strip().lower()
        password = str(data.get("password", ""))
        if not name or len(name) > 60:
            return jsonify({"error": "Enter a name between 1 and 60 characters."}), 400
        if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email) or len(email) > 254:
            return jsonify({"error": "Enter a valid email address."}), 400
        if len(password) < 8 or len(password) > 128:
            return jsonify({"error": "Use a password between 8 and 128 characters."}), 400
        db = get_db()
        try:
            cursor = db.execute(
                "INSERT INTO users (name, email, password_hash, created_at) VALUES (?, ?, ?, ?)",
                (name, email, generate_password_hash(password), utc_now()),
            )
            db.commit()
        except sqlite3.IntegrityError:
            return jsonify({"error": "An account with that email already exists."}), 409
        session.clear()
        session["user_id"] = cursor.lastrowid
        session["csrf_token"] = secrets.token_urlsafe(32)
        return jsonify({"user": {"id": cursor.lastrowid, "name": name, "email": email},
                        "csrf_token": session["csrf_token"]}), 201

    @app.post("/api/login")
    def login():
        csrf_error = require_csrf()
        if csrf_error:
            return csrf_error
        data = request.get_json(silent=True) or {}
        email = str(data.get("email", "")).strip().lower()
        password = str(data.get("password", ""))
        user = get_db().execute(
            "SELECT id, name, email, password_hash FROM users WHERE email = ?", (email,)
        ).fetchone()
        if user is None or not check_password_hash(user["password_hash"], password):
            return jsonify({"error": "Email or password is incorrect."}), 401
        session.clear()
        session["user_id"] = user["id"]
        session["csrf_token"] = secrets.token_urlsafe(32)
        return jsonify({"user": {"id": user["id"], "name": user["name"], "email": user["email"]},
                        "csrf_token": session["csrf_token"]})

    @app.post("/api/logout")
    def logout():
        csrf_error = require_csrf()
        if csrf_error:
            return csrf_error
        session.clear()
        session["csrf_token"] = secrets.token_urlsafe(32)
        return jsonify({"ok": True, "csrf_token": session["csrf_token"]})

    @app.get("/api/dashboard")
    def dashboard():
        user, error = login_required()
        if error:
            return error
        db = get_db()
        completed = db.execute(
            "SELECT course_slug, lesson_slug FROM user_progress WHERE user_id = ?",
            (user["id"],),
        ).fetchall()
        completed_set = {(row["course_slug"], row["lesson_slug"]) for row in completed}
        courses = []
        for course in COURSES:
            lessons = [
                {**lesson, "completed": (course["slug"], lesson["slug"]) in completed_set}
                for lesson in course["lessons"]
            ]
            courses.append({
                **course, "lessons": lessons,
                "completed_count": sum(lesson["completed"] for lesson in lessons),
            })
        conversations = db.execute(
            "SELECT id, title, updated_at FROM conversations WHERE user_id = ? "
            "ORDER BY updated_at DESC LIMIT 20",
            (user["id"],),
        ).fetchall()
        return jsonify({
            "courses": courses,
            "completed_count": len(completed_set),
            "conversation_count": len(conversations),
            "conversations": [dict(row) for row in conversations],
        })

    @app.get("/api/courses/<course_slug>/lessons/<lesson_slug>")
    def get_lesson(course_slug, lesson_slug):
        user, error = login_required()
        if error:
            return error
        course = next((item for item in COURSES if item["slug"] == course_slug), None)
        lesson = next(
            (item for item in course["lessons"] if item["slug"] == lesson_slug),
            None,
        ) if course else None
        content = LESSON_CONTENT.get((course_slug, lesson_slug))
        if lesson is None or content is None:
            return jsonify({"error": "Lesson not found."}), 404
        completed = get_db().execute(
            "SELECT 1 FROM user_progress WHERE user_id = ? AND course_slug = ? AND lesson_slug = ?",
            (user["id"], course_slug, lesson_slug),
        ).fetchone() is not None
        return jsonify({
            "course_name": course["name"],
            "lesson": lesson,
            "completed": completed,
            **content,
        })

    @app.post("/api/progress")
    def progress():
        csrf_error = require_csrf()
        if csrf_error:
            return csrf_error
        user, error = login_required()
        if error:
            return error
        data = request.get_json(silent=True) or {}
        course_slug = str(data.get("course_slug", ""))
        lesson_slug = str(data.get("lesson_slug", ""))
        course = next((item for item in COURSES if item["slug"] == course_slug), None)
        if course is None or not any(
            lesson["slug"] == lesson_slug for lesson in course["lessons"]
        ):
            return jsonify({"error": "Choose a lesson from the course catalog."}), 400
        get_db().execute(
            "INSERT OR IGNORE INTO user_progress (user_id, course_slug, lesson_slug, completed_at) "
            "VALUES (?, ?, ?, ?)",
            (user["id"], course_slug, lesson_slug, utc_now()),
        )
        get_db().commit()
        return jsonify({"ok": True})

    @app.post("/api/conversations")
    def create_conversation():
        csrf_error = require_csrf()
        if csrf_error:
            return csrf_error
        user, error = login_required()
        if error:
            return error
        title = "New learning session"
        now = utc_now()
        cursor = get_db().execute(
            "INSERT INTO conversations (user_id, title, created_at, updated_at) VALUES (?, ?, ?, ?)",
            (user["id"], title, now, now),
        )
        get_db().commit()
        return jsonify({"id": cursor.lastrowid, "title": title, "messages": []}), 201

    @app.get("/api/conversations/<int:conversation_id>")
    def get_conversation(conversation_id):
        user, error = login_required()
        if error:
            return error
        db = get_db()
        conversation = db.execute(
            "SELECT id, title FROM conversations WHERE id = ? AND user_id = ?",
            (conversation_id, user["id"]),
        ).fetchone()
        if conversation is None:
            return jsonify({"error": "Conversation not found."}), 404
        messages = db.execute(
            "SELECT role, content, created_at FROM messages "
            "WHERE conversation_id = ? ORDER BY id",
            (conversation_id,),
        ).fetchall()
        return jsonify({"id": conversation["id"], "title": conversation["title"],
                        "messages": [dict(row) for row in messages]})

    @app.post("/api/chat")
    def chat():
        csrf_error = require_csrf()
        if csrf_error:
            return csrf_error
        user, error = login_required()
        if error:
            return error
        data = request.get_json(silent=True) or {}
        message = str(data.get("message", "")).strip()
        conversation_id = data.get("conversation_id")
        if not message or len(message) > 4000:
            return jsonify({"error": "Write a message up to 4,000 characters."}), 400
        try:
            conversation_id = int(conversation_id)
        except (TypeError, ValueError):
            return jsonify({"error": "Start a learning session before sending a message."}), 400

        db = get_db()
        conversation = db.execute(
            "SELECT id, title FROM conversations WHERE id = ? AND user_id = ?",
            (conversation_id, user["id"]),
        ).fetchone()
        if conversation is None:
            return jsonify({"error": "Conversation not found."}), 404
        history = db.execute(
            "SELECT role, content FROM messages WHERE conversation_id = ? "
            "ORDER BY id DESC LIMIT 12",
            (conversation_id,),
        ).fetchall()
        history = list(reversed([dict(row) for row in history]))
        try:
            reply = generate_tutor_reply(history, message)
        except RuntimeError as error:
            return jsonify({"error": str(error)}), 502

        now = utc_now()
        db.execute(
            "INSERT INTO messages (conversation_id, role, content, created_at) VALUES (?, 'user', ?, ?)",
            (conversation_id, message, now),
        )
        db.execute(
            "INSERT INTO messages (conversation_id, role, content, created_at) "
            "VALUES (?, 'assistant', ?, ?)",
            (conversation_id, reply, now),
        )
        if conversation["title"] == "New learning session":
            title = message[:42] + ("..." if len(message) > 42 else "")
            db.execute("UPDATE conversations SET title = ? WHERE id = ?", (title, conversation_id))
        db.execute("UPDATE conversations SET updated_at = ? WHERE id = ?", (now, conversation_id))
        db.commit()
        return jsonify({"reply": reply, "title": (
            message[:42] + ("..." if len(message) > 42 else "")
            if conversation["title"] == "New learning session" else conversation["title"]
        )})

    return app


app = create_app()


if __name__ == "__main__":
    app.run(
        host=os.environ.get("HOST", "127.0.0.1"),
        port=int(os.environ.get("PORT", "5000")),
        debug=os.environ.get("FLASK_DEBUG", "").lower() == "true",
    )
