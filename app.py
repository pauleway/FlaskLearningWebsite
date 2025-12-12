from flask import Flask, render_template, jsonify

app = Flask(__name__)

# Home page
@app.route("/")
def index():
    return render_template("index.html")

# Learning pages
@app.route("/learning")
def learning():
    return render_template("learning/index.html")

@app.route("/learning/basics")
def learning_basics():
    return render_template("learning/basics.html")

@app.route("/learning/logic")
def learning_logic():
    return render_template("learning/logic.html")

@app.route("/learning/loops")
def learning_loops():
    return render_template("learning/loops.html")

@app.route("/learning/functions")
def learning_functions():
    return render_template("learning/functions.html")

@app.route("/learning/events")
def learning_events():
    return render_template("learning/events.html")

@app.route("/learning/data")
def learning_data():
    return render_template("learning/data.html")

# Practice page
@app.route("/practice")
def practice():
    return render_template("practice.html")

# Challenge page
@app.route("/challenge")
def challenge():
    return render_template("challenge.html")

# P5 Challenges page
@app.route("/p5-challenges")
def p5_challenges():
    return render_template("p5-challenge.html")

# About page
@app.route("/about")
def about():
    return render_template("about.html")

# Practice questions endpoint
@app.route("/api/practice/questions/<topic>")
def get_practice_questions(topic):
    """Return practice questions for a given topic"""
    questions_data = {
        "basics": [
            {
                "id": 1,
                "question": "What keyword is used to declare a variable that cannot be reassigned?",
                "options": ["var", "let", "const", "variable"],
                "correct": 2
            },
            {
                "id": 2,
                "question": "Which of the following is NOT a JavaScript data type?",
                "options": ["String", "Number", "Boolean", "Float"],
                "correct": 3
            },
            {
                "id": 3,
                "question": "What is the result of: '5' + 3?",
                "options": ["8", "53", "Error", "undefined"],
                "correct": 1
            },
            {
                "id": 4,
                "question": "Which operator is used for strict equality comparison?",
                "options": ["==", "===", "=", "!="],
                "correct": 1
            },
            {
                "id": 5,
                "question": "What does the typeof operator return for an array?",
                "options": ["array", "object", "Array", "undefined"],
                "correct": 1
            }
        ],
        "logic": [
            {
                "id": 1,
                "question": "What will be the output: if (5 > 3 && 2 < 1) { console.log('Yes'); } else { console.log('No'); }",
                "options": ["Yes", "No", "Error", "undefined"],
                "correct": 1
            },
            {
                "id": 2,
                "question": "Which logical operator returns true if at least one condition is true?",
                "options": ["&&", "||", "!", "=="],
                "correct": 1
            },
            {
                "id": 3,
                "question": "What is the result of: !true?",
                "options": ["true", "false", "undefined", "Error"],
                "correct": 1
            },
            {
                "id": 4,
                "question": "In a switch statement, what keyword is used to exit a case?",
                "options": ["exit", "break", "return", "stop"],
                "correct": 1
            },
            {
                "id": 5,
                "question": "What does the ternary operator syntax look like?",
                "options": ["condition ? value1 : value2", "condition : value1 ? value2", "value1 ? condition : value2", "condition ? : value"],
                "correct": 0
            }
        ],
        "loops": [
            {
                "id": 1,
                "question": "How many times will this loop execute: for (let i = 0; i < 5; i++) { }",
                "options": ["4", "5", "6", "Infinite"],
                "correct": 1
            },
            {
                "id": 2,
                "question": "Which loop executes at least once, even if the condition is false?",
                "options": ["for", "while", "do...while", "for...of"],
                "correct": 2
            },
            {
                "id": 3,
                "question": "What keyword is used to skip the current iteration of a loop?",
                "options": ["break", "continue", "skip", "next"],
                "correct": 1
            },
            {
                "id": 4,
                "question": "Which loop is best for iterating over array elements?",
                "options": ["for...in", "for...of", "while", "do...while"],
                "correct": 1
            },
            {
                "id": 5,
                "question": "What will happen if you forget the increment in a for loop?",
                "options": ["Syntax error", "Infinite loop", "Loop won't run", "Nothing"],
                "correct": 1
            }
        ],
        "functions": [
            {
                "id": 1,
                "question": "What keyword is used to return a value from a function?",
                "options": ["return", "break", "exit", "output"],
                "correct": 0
            },
            {
                "id": 2,
                "question": "What is the result of: (x => x * 2)(5)?",
                "options": ["10", "7", "Error", "undefined"],
                "correct": 0
            },
            {
                "id": 3,
                "question": "What is a function parameter?",
                "options": ["The value returned by a function", "A variable passed to a function", "The function name", "A function inside another function"],
                "correct": 1
            },
            {
                "id": 4,
                "question": "What does 'this' refer to in a regular function?",
                "options": ["The function itself", "The global object", "Depends on how it's called", "Always undefined"],
                "correct": 2
            },
            {
                "id": 5,
                "question": "Can arrow functions have default parameters?",
                "options": ["Yes", "No", "Only in strict mode", "Only with one parameter"],
                "correct": 0
            }
        ],
        "events": [
            {
                "id": 1,
                "question": "Which method is used to attach an event listener to an element?",
                "options": ["addEventListener()", "attachEvent()", "onEvent()", "listen()"],
                "correct": 0
            },
            {
                "id": 2,
                "question": "What is the first parameter of addEventListener()?",
                "options": ["The handler function", "The event type", "The element", "The options object"],
                "correct": 1
            },
            {
                "id": 3,
                "question": "Which event fires when a user clicks an element?",
                "options": ["mouseover", "click", "focus", "change"],
                "correct": 1
            },
            {
                "id": 4,
                "question": "What does event.preventDefault() do?",
                "options": ["Stops event propagation", "Prevents default browser behavior", "Removes the event listener", "Cancels the event"],
                "correct": 1
            },
            {
                "id": 5,
                "question": "Which event fires when a form is submitted?",
                "options": ["submit", "form", "send", "post"],
                "correct": 0
            }
        ],
        "data": [
            {
                "id": 1,
                "question": "What method adds an element to the end of an array?",
                "options": ["push()", "pop()", "shift()", "unshift()"],
                "correct": 0
            },
            {
                "id": 2,
                "question": "How do you access a property of an object?",
                "options": ["object.property or object['property']", "object->property", "object::property", "object[property] only"],
                "correct": 0
            },
            {
                "id": 3,
                "question": "What does JSON.stringify() do?",
                "options": ["Parses a JSON string", "Converts an object to a JSON string", "Validates JSON", "Creates a new object"],
                "correct": 1
            },
            {
                "id": 4,
                "question": "Which method creates a new array with transformed elements?",
                "options": ["filter()", "map()", "reduce()", "forEach()"],
                "correct": 1
            },
            {
                "id": 5,
                "question": "What is the result of: [1, 2, 3].length?",
                "options": ["2", "3", "4", "undefined"],
                "correct": 1
            }
        ]
    }
    
    if topic in questions_data:
        return jsonify({"questions": questions_data[topic]})
    else:
        return jsonify({"error": "Topic not found"}), 404

# Challenges data (shared)
CHALLENGES_DATA = [
        {
            "id": 1,
            "title": "Hello World",
            "category": "javascript",
            "difficulty": "easy",
            "description": "Write a program that displays 'Hello, World!' in the console and on the page.",
            "starterCode": "// Write your code here\nconsole.log('Hello, World!');\n\nconst output = document.getElementById('output');\noutput.innerHTML = '<h1>Hello, World!</h1>';"
        },
        {
            "id": 2,
            "title": "Simple Calculator",
            "category": "javascript",
            "difficulty": "easy",
            "description": "Create a calculator that can add, subtract, multiply, and divide two numbers. Display the result on the page.",
            "starterCode": "// Create a simple calculator\nlet num1 = 10;\nlet num2 = 5;\n\n// Your code here\nlet sum = num1 + num2;\nlet difference = num1 - num2;\nlet product = num1 * num2;\nlet quotient = num1 / num2;\n\n// Display results\nconst output = document.getElementById('output');\noutput.innerHTML = `\n  <h2>Calculator Results</h2>\n  <p>Sum: ${sum}</p>\n  <p>Difference: ${difference}</p>\n  <p>Product: ${product}</p>\n  <p>Quotient: ${quotient}</p>\n`;"
        },
        {
            "id": 3,
            "title": "Array Manipulation",
            "category": "javascript",
            "difficulty": "medium",
            "description": "Given an array of numbers, find the sum, average, and largest number. Display the results.",
            "starterCode": "// Array manipulation challenge\nlet numbers = [5, 10, 15, 20, 25];\n\n// Your code here\nlet sum = 0;\nlet max = numbers[0];\n\nfor (let i = 0; i < numbers.length; i++) {\n  sum += numbers[i];\n  if (numbers[i] > max) {\n    max = numbers[i];\n  }\n}\n\nlet average = sum / numbers.length;\n\n// Display results\nconst output = document.getElementById('output');\noutput.innerHTML = `\n  <h2>Array Analysis</h2>\n  <p>Array: [${numbers.join(', ')}]</p>\n  <p>Sum: ${sum}</p>\n  <p>Average: ${average}</p>\n  <p>Largest: ${max}</p>\n`;"
        },
        {
            "id": 4,
            "title": "Interactive Counter",
            "category": "javascript",
            "difficulty": "medium",
            "description": "Create an interactive counter with buttons to increment, decrement, and reset. Display the current count.",
            "starterCode": "// Interactive counter\nlet count = 0;\n\n// Create HTML elements\nconst output = document.getElementById('output');\noutput.innerHTML = `\n  <div style='text-align: center; padding: 20px;'>\n    <h2>Counter: <span id='count'>0</span></h2>\n    <button id='increment'>+</button>\n    <button id='decrement'>-</button>\n    <button id='reset'>Reset</button>\n  </div>\n`;\n\n// Your code here\nconst countDisplay = document.getElementById('count');\nconst incrementBtn = document.getElementById('increment');\nconst decrementBtn = document.getElementById('decrement');\nconst resetBtn = document.getElementById('reset');\n\nincrementBtn.addEventListener('click', () => {\n  count++;\n  countDisplay.textContent = count;\n});\n\ndecrementBtn.addEventListener('click', () => {\n  count--;\n  countDisplay.textContent = count;\n});\n\nresetBtn.addEventListener('click', () => {\n  count = 0;\n  countDisplay.textContent = count;\n});"
        },
        {
            "id": 5,
            "title": "Todo List",
            "category": "javascript",
            "difficulty": "hard",
            "description": "Build a todo list where you can add items, mark them as complete, and remove them.",
            "starterCode": "// Todo List Application\nlet todos = [];\n\n// Create HTML structure\nconst output = document.getElementById('output');\noutput.innerHTML = `\n  <div style='max-width: 500px; margin: 0 auto; padding: 20px;'>\n    <h2>Todo List</h2>\n    <input type='text' id='todoInput' placeholder='Enter a task...' style='width: 70%; padding: 8px;'>\n    <button id='addBtn' style='padding: 8px 15px;'>Add</button>\n    <ul id='todoList' style='list-style: none; padding: 0; margin-top: 20px;'></ul>\n  </div>\n`;\n\n// Your code here\nconst todoInput = document.getElementById('todoInput');\nconst addBtn = document.getElementById('addBtn');\nconst todoList = document.getElementById('todoList');\n\nfunction renderTodos() {\n  todoList.innerHTML = todos.map((todo, index) => `\n    <li style='padding: 10px; margin: 5px 0; background: #f0f0f0; border-radius: 4px; display: flex; justify-content: space-between; align-items: center;'>\n      <span style='text-decoration: ${todo.completed ? 'line-through' : 'none'}'>${todo.text}</span>\n      <div>\n        <button onclick='toggleTodo(${index})' style='margin-right: 5px;'>${todo.completed ? 'Undo' : 'Complete'}</button>\n        <button onclick='removeTodo(${index})'>Delete</button>\n      </div>\n    </li>\n  `).join('');\n}\n\nwindow.toggleTodo = (index) => {\n  todos[index].completed = !todos[index].completed;\n  renderTodos();\n};\n\nwindow.removeTodo = (index) => {\n  todos.splice(index, 1);\n  renderTodos();\n};\n\naddBtn.addEventListener('click', () => {\n  const text = todoInput.value.trim();\n  if (text) {\n    todos.push({ text, completed: false });\n    todoInput.value = '';\n    renderTodos();\n  }\n});\n\ntodoInput.addEventListener('keypress', (e) => {\n  if (e.key === 'Enter') {\n    addBtn.click();\n  }\n});"
        },
        {
            "id": 6,
            "title": "P5: Draw a Circle",
            "category": "p5",
            "difficulty": "easy",
            "description": "Use P5.js to draw a circle in the center of the canvas. Make it colorful!",
            "starterCode": "// P5.js - Draw a Circle\nfunction setup() {\n  createCanvas(400, 400);\n}\n\nfunction draw() {\n  background(220);\n  \n  // Your code here\n  fill(255, 100, 100);\n  ellipse(200, 200, 100, 100);\n}"
        },
        {
            "id": 7,
            "title": "P5: Bouncing Ball",
            "category": "p5",
            "difficulty": "medium",
            "description": "Create a ball that bounces around the canvas, changing direction when it hits the edges.",
            "starterCode": "// P5.js - Bouncing Ball\nlet x = 200;\nlet y = 200;\nlet speedX = 3;\nlet speedY = 4;\n\nfunction setup() {\n  createCanvas(400, 400);\n}\n\nfunction draw() {\n  background(220);\n  \n  // Your code here\n  x += speedX;\n  y += speedY;\n  \n  // Bounce off edges\n  if (x > width - 25 || x < 25) {\n    speedX *= -1;\n  }\n  if (y > height - 25 || y < 25) {\n    speedY *= -1;\n  }\n  \n  fill(100, 150, 255);\n  ellipse(x, y, 50, 50);\n}"
        },
        {
            "id": 8,
            "title": "P5: Interactive Drawing",
            "category": "p5",
            "difficulty": "medium",
            "description": "Create an interactive drawing tool where you can draw on the canvas by moving your mouse.",
            "starterCode": "// P5.js - Interactive Drawing\nfunction setup() {\n  createCanvas(400, 400);\n  background(255);\n}\n\nfunction draw() {\n  // Your code here\n  if (mouseIsPressed) {\n    fill(0);\n    noStroke();\n    ellipse(mouseX, mouseY, 10, 10);\n  }\n}\n\nfunction mousePressed() {\n  // Optional: add click effects\n}"
        },
        {
            "id": 9,
            "title": "P5: Colorful Particles",
            "category": "p5",
            "difficulty": "hard",
            "description": "Create colorful particles that move around the screen. Make them change color over time!",
            "starterCode": "// P5.js - Colorful Particles\nlet particles = [];\n\nfunction setup() {\n  createCanvas(400, 400);\n  \n  // Create particles\n  for (let i = 0; i < 50; i++) {\n    particles.push({\n      x: random(width),\n      y: random(height),\n      speedX: random(-2, 2),\n      speedY: random(-2, 2),\n      color: color(random(255), random(255), random(255))\n    });\n  }\n}\n\nfunction draw() {\n  background(0, 10);\n  \n  // Your code here\n  for (let particle of particles) {\n    particle.x += particle.speedX;\n    particle.y += particle.speedY;\n    \n    // Wrap around edges\n    if (particle.x > width) particle.x = 0;\n    if (particle.x < 0) particle.x = width;\n    if (particle.y > height) particle.y = 0;\n    if (particle.y < 0) particle.y = height;\n    \n    fill(particle.color);\n    noStroke();\n    ellipse(particle.x, particle.y, 5, 5);\n  }\n}"
        },
        {
            "id": 10,
            "title": "P5: Simple Game - Catch the Ball",
            "category": "p5",
            "difficulty": "hard",
            "description": "Create a simple game where you control a paddle to catch falling balls. Score points for each catch!",
            "starterCode": "// P5.js - Catch the Ball Game\nlet paddleX;\nlet ballX, ballY;\nlet ballSpeed;\nlet score = 0;\n\nfunction setup() {\n  createCanvas(400, 400);\n  paddleX = width / 2;\n  ballX = random(width);\n  ballY = 0;\n  ballSpeed = 3;\n}\n\nfunction draw() {\n  background(220);\n  \n  // Draw paddle\n  fill(100);\n  rect(paddleX - 50, height - 20, 100, 10);\n  \n  // Move paddle with mouse\n  paddleX = mouseX;\n  \n  // Your code here\n  // Move ball\n  ballY += ballSpeed;\n  \n  // Draw ball\n  fill(255, 100, 100);\n  ellipse(ballX, ballY, 20, 20);\n  \n  // Check collision\n  if (ballY > height - 30 && ballX > paddleX - 50 && ballX < paddleX + 50) {\n    score++;\n    ballY = 0;\n    ballX = random(width);\n  }\n  \n  // Reset if ball falls\n  if (ballY > height) {\n    ballY = 0;\n    ballX = random(width);\n  }\n  \n  // Display score\n  fill(0);\n  textSize(20);\n  text('Score: ' + score, 10, 30);\n}"
        }
    ]

# Challenges endpoint
@app.route("/api/challenges")
def get_challenges():
    """Return all JavaScript challenges (excluding P5)"""
    js_challenges = [c for c in CHALLENGES_DATA if c["category"] == "javascript"]
    return jsonify({"challenges": js_challenges})

@app.route("/api/p5-challenges")
def get_p5_challenges():
    """Return all P5.js challenges"""
    p5_challenges = [c for c in CHALLENGES_DATA if c["category"] == "p5"]
    return jsonify({"challenges": p5_challenges})

@app.route("/api/challenges/<int:challenge_id>")
def get_challenge(challenge_id):
    """Return a specific challenge by ID"""
    challenge = next((c for c in CHALLENGES_DATA if c["id"] == challenge_id), None)
    if challenge:
        return jsonify(challenge)
    else:
        return jsonify({"error": "Challenge not found"}), 404

if __name__ == "__main__":
    app.run(debug=True, port=8001)
