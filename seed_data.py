from app import app, db
from models import User, Course, Module, Assignment
from werkzeug.security import generate_password_hash
from datetime import datetime, timedelta
import random

def seed_database():
    print("Starting database seeding...")
    
    with app.app_context():
        # Check if we need to seed data (based on courses, not just users)
        if Course.query.count() >= 5:
            print("Database already has course data. Skipping seed.")
            return
        
        # Create instructor users
        instructors = [
            {
                'username': 'prof_smith',
                'email': 'smith@example.com',
                'password': 'password123',
                'first_name': 'John',
                'last_name': 'Smith',
                'role': 'instructor'
            },
            {
                'username': 'prof_johnson',
                'email': 'johnson@example.com',
                'password': 'password123',
                'first_name': 'Emily',
                'last_name': 'Johnson',
                'role': 'instructor'
            },
            {
                'username': 'tech_expert',
                'email': 'techexpert@example.com',
                'password': 'password123',
                'first_name': 'Alex',
                'last_name': 'Tech',
                'role': 'instructor'
            }
        ]
        
        # Create student users
        students = [
            {
                'username': 'student1',
                'email': 'student1@example.com',
                'password': 'password123',
                'first_name': 'Sarah',
                'last_name': 'Jones',
                'role': 'student'
            },
            {
                'username': 'student2',
                'email': 'student2@example.com',
                'password': 'password123',
                'first_name': 'Mike',
                'last_name': 'Thompson',
                'role': 'student'
            }
        ]
        
        # Add all users to database
        all_users = instructors + students
        for user_data in all_users:
            user = User(
                username=user_data['username'],
                email=user_data['email'],
                first_name=user_data['first_name'],
                last_name=user_data['last_name'],
                role=user_data['role'],
                password_hash=generate_password_hash(user_data['password'])
            )
            db.session.add(user)
        
        db.session.commit()
        print(f"Added {len(all_users)} users")
        
        # Get the instructor users for reference
        john = User.query.filter_by(username='prof_smith').first()
        emily = User.query.filter_by(username='prof_johnson').first()
        alex = User.query.filter_by(username='tech_expert').first()
        
        # Create courses
        courses = [
            {
                'title': 'Introduction to Python Programming',
                'description': 'Learn the fundamentals of Python programming, from basic syntax to advanced concepts. Perfect for beginners with no programming experience.',
                'image_url': 'https://img.freepik.com/free-vector/gradient-python-logo_23-2150213573.jpg',
                'instructor': john
            },
            {
                'title': 'Web Development Bootcamp',
                'description': 'A comprehensive course covering HTML, CSS, JavaScript, and modern frameworks. Build responsive websites and web applications from scratch.',
                'image_url': 'https://img.freepik.com/free-photo/html-css-collage-concept-with-person_23-2150062008.jpg',
                'instructor': emily
            },
            {
                'title': 'Data Science and Machine Learning',
                'description': 'Master data analysis, visualization, and machine learning algorithms. Learn to extract insights from data and build predictive models.',
                'image_url': 'https://img.freepik.com/free-vector/big-data-analytics-abstract-concept-illustration_335657-4819.jpg',
                'instructor': alex
            },
            {
                'title': 'Mobile App Development with Flutter',
                'description': 'Build beautiful, natively compiled applications for mobile, web, and desktop from a single codebase with Flutter.',
                'image_url': 'https://img.freepik.com/free-vector/app-development-banner_33099-1720.jpg',
                'instructor': john
            },
            {
                'title': 'Advanced JavaScript Concepts',
                'description': 'Dive deep into JavaScript with topics like closures, prototypes, async/await, and functional programming. For intermediate developers.',
                'image_url': 'https://img.freepik.com/free-vector/javascript-abstract-concept-illustration_335657-3798.jpg',
                'instructor': emily
            }
        ]
        
        # Add courses to database and create modules and assignments
        for course_data in courses:
            course = Course(
                title=course_data['title'],
                description=course_data['description'],
                image_url=course_data['image_url'],
                instructor_id=course_data['instructor'].id
            )
            db.session.add(course)
            db.session.flush()  # Flush to get course ID
            
            # Create modules for this course
            create_modules_for_course(course)
            
            # Create assignments for this course
            create_assignments_for_course(course)
        
        db.session.commit()
        print(f"Added {len(courses)} courses with modules and assignments")
        print("Database seeding completed successfully!")

def create_modules_for_course(course):
    """Create appropriate modules based on the course title"""
    
    modules = []
    
    if "Python" in course.title:
        modules = [
            {
                'title': 'Getting Started with Python',
                'content': '''
                <h3>Welcome to Python Programming!</h3>
                <p>Python is a high-level, interpreted programming language known for its readability and simplicity. In this module, you'll learn the basics of Python syntax and how to set up your development environment.</p>
                
                <h4>Setting Up Your Environment</h4>
                <p>First, you'll need to install Python on your computer. Visit <a href="https://www.python.org/downloads/" target="_blank">python.org</a> to download the latest version.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/YYXdXT2l-Gg" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Your First Python Program</h4>
                <p>Let's write a simple "Hello, World!" program:</p>
                
                <pre class="code-block">
print("Hello, World!")
                </pre>
                
                <p>Run this code and you should see the text "Hello, World!" displayed in your console.</p>
                '''
            },
            {
                'title': 'Variables and Data Types',
                'content': '''
                <h3>Understanding Variables and Data Types</h3>
                <p>In Python, variables are used to store data values. Unlike other programming languages, Python has no command for declaring a variable. A variable is created the moment you first assign a value to it.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/khKv-8q7YmY" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Basic Data Types</h4>
                <ul>
                    <li><strong>Integers:</strong> Whole numbers like 3, 100, -10</li>
                    <li><strong>Floats:</strong> Decimal numbers like 3.14, 0.001, -2.5</li>
                    <li><strong>Strings:</strong> Text enclosed in quotes like "Hello" or 'Python'</li>
                    <li><strong>Booleans:</strong> True or False values</li>
                </ul>
                
                <h4>Examples:</h4>
                <pre class="code-block">
# Integer
age = 25

# Float
pi = 3.14159

# String
name = "Alice"

# Boolean
is_student = True
                </pre>
                
                <p>Try creating your own variables with different data types!</p>
                '''
            },
            {
                'title': 'Control Flow: Conditionals and Loops',
                'content': '''
                <h3>Control Flow in Python</h3>
                <p>Control flow statements allow you to control the order in which your code executes based on conditions and loops.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/Zp5MuPOtsSY" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Conditional Statements</h4>
                <p>Use if, elif, and else to execute code conditionally:</p>
                
                <pre class="code-block">
age = 20

if age < 18:
    print("You are a minor")
elif age >= 18 and age < 65:
    print("You are an adult")
else:
    print("You are a senior")
                </pre>
                
                <h4>Loops</h4>
                <p>Python has two main types of loops:</p>
                
                <p><strong>For Loops:</strong></p>
                <pre class="code-block">
# Iterate over a sequence
for i in range(5):
    print(i)  # Prints 0, 1, 2, 3, 4
                </pre>
                
                <p><strong>While Loops:</strong></p>
                <pre class="code-block">
# Execute code as long as a condition is true
count = 0
while count < 5:
    print(count)
    count += 1  # Increment counter
                </pre>
                
                <p>Practice these control structures to gain confidence in controlling your program's flow!</p>
                '''
            }
        ]
    elif "Web Development" in course.title:
        modules = [
            {
                'title': 'HTML Fundamentals',
                'content': '''
                <h3>Introduction to HTML</h3>
                <p>HTML (HyperText Markup Language) is the standard markup language for creating web pages. It describes the structure of a web page using elements represented by tags.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/UB1O30fR-EE" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Basic HTML Structure</h4>
                <pre class="code-block">
&lt;!DOCTYPE html&gt;
&lt;html&gt;
&lt;head&gt;
    &lt;title&gt;My First Webpage&lt;/title&gt;
&lt;/head&gt;
&lt;body&gt;
    &lt;h1&gt;Hello, World!&lt;/h1&gt;
    &lt;p&gt;This is my first web page.&lt;/p&gt;
&lt;/body&gt;
&lt;/html&gt;
                </pre>
                
                <h4>Common HTML Elements</h4>
                <ul>
                    <li><strong>Headings:</strong> &lt;h1&gt; through &lt;h6&gt;</li>
                    <li><strong>Paragraphs:</strong> &lt;p&gt;</li>
                    <li><strong>Links:</strong> &lt;a href="url"&gt;link text&lt;/a&gt;</li>
                    <li><strong>Images:</strong> &lt;img src="image.jpg" alt="description"&gt;</li>
                    <li><strong>Lists:</strong> &lt;ul&gt;, &lt;ol&gt;, and &lt;li&gt;</li>
                </ul>
                
                <p>Try creating a simple HTML page with these elements!</p>
                '''
            },
            {
                'title': 'CSS Styling',
                'content': '''
                <h3>Styling with CSS</h3>
                <p>CSS (Cascading Style Sheets) is used to style the HTML elements on your web page. It controls layout, colors, fonts, and much more.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/1PnVor36_40" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>CSS Syntax</h4>
                <pre class="code-block">
selector {
    property: value;
    another-property: value;
}
                </pre>
                
                <h4>Ways to Add CSS</h4>
                <ol>
                    <li><strong>Inline CSS:</strong> Using the style attribute in HTML elements</li>
                    <li><strong>Internal CSS:</strong> Using the &lt;style&gt; tag in the &lt;head&gt; section</li>
                    <li><strong>External CSS:</strong> Using a separate .css file linked with &lt;link&gt; tag</li>
                </ol>
                
                <h4>Example:</h4>
                <pre class="code-block">
/* External CSS file */
body {
    font-family: Arial, sans-serif;
    background-color: #f4f4f4;
    margin: 0;
    padding: 0;
}

h1 {
    color: #333;
    text-align: center;
}

.container {
    width: 80%;
    margin: auto;
    overflow: hidden;
}
                </pre>
                
                <p>Practice applying different styles to your HTML elements!</p>
                '''
            },
            {
                'title': 'JavaScript Basics',
                'content': '''
                <h3>Introduction to JavaScript</h3>
                <p>JavaScript is a programming language that makes websites interactive. It allows you to create dynamic content, control multimedia, animate images, and much more.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/W6NZfCO5SIk" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Adding JavaScript to HTML</h4>
                <pre class="code-block">
&lt;!-- Internal JavaScript --&gt;
&lt;script&gt;
    document.getElementById("demo").innerHTML = "Hello JavaScript!";
&lt;/script&gt;

&lt;!-- External JavaScript --&gt;
&lt;script src="script.js"&gt;&lt;/script&gt;
                </pre>
                
                <h4>JavaScript Syntax</h4>
                <pre class="code-block">
// Variables
let name = "John";
const age = 30;
var isStudent = true;

// Functions
function greet() {
    return "Hello, " + name + "!";
}

// Events
document.querySelector("button").addEventListener("click", function() {
    alert("Button was clicked!");
});
                </pre>
                
                <h4>DOM Manipulation</h4>
                <p>JavaScript can change HTML content, attribute values, styles, and respond to user events.</p>
                <pre class="code-block">
// Change content
document.getElementById("demo").innerHTML = "New text";

// Change attribute
document.getElementById("myImage").src = "newimage.jpg";

// Change style
document.getElementById("demo").style.color = "blue";
                </pre>
                
                <p>Start experimenting with JavaScript to make your web pages interactive!</p>
                '''
            }
        ]
    elif "Data Science" in course.title:
        modules = [
            {
                'title': 'Introduction to Data Analysis',
                'content': '''
                <h3>Getting Started with Data Analysis</h3>
                <p>Data analysis is the process of inspecting, cleansing, transforming, and modeling data to discover useful information and support decision-making.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/r-uOLxNrNk8" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Key Python Libraries for Data Analysis</h4>
                <ul>
                    <li><strong>NumPy:</strong> For numerical computing</li>
                    <li><strong>Pandas:</strong> For data manipulation and analysis</li>
                    <li><strong>Matplotlib:</strong> For data visualization</li>
                    <li><strong>Seaborn:</strong> For statistical data visualization</li>
                </ul>
                
                <h4>Setting Up Your Environment</h4>
                <pre class="code-block">
# Install the necessary packages
pip install numpy pandas matplotlib seaborn

# Import the libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
                </pre>
                
                <h4>Loading and Exploring Data</h4>
                <pre class="code-block">
# Load a CSV file
df = pd.read_csv('data.csv')

# View the first few rows
print(df.head())

# Get information about the dataset
print(df.info())

# Statistical summary
print(df.describe())
                </pre>
                
                <p>Start your data analysis journey by practicing with these fundamental techniques!</p>
                '''
            },
            {
                'title': 'Data Visualization Techniques',
                'content': '''
                <h3>Visualizing Data</h3>
                <p>Data visualization is the graphical representation of information and data. It helps to understand patterns, trends, and insights that might not be apparent in raw data.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/UO98lJQ3QGI" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Common Plot Types</h4>
                <ul>
                    <li><strong>Line Plot:</strong> For trends over time</li>
                    <li><strong>Bar Plot:</strong> For comparing categories</li>
                    <li><strong>Histogram:</strong> For distribution of data</li>
                    <li><strong>Scatter Plot:</strong> For relationships between variables</li>
                    <li><strong>Box Plot:</strong> For statistical distribution</li>
                    <li><strong>Heatmap:</strong> For visualizing correlations</li>
                </ul>
                
                <h4>Visualization Examples</h4>
                <pre class="code-block">
# Line plot
plt.figure(figsize=(10, 6))
plt.plot(df['date'], df['value'])
plt.title('Trend Over Time')
plt.xlabel('Date')
plt.ylabel('Value')
plt.show()

# Bar plot
plt.figure(figsize=(10, 6))
sns.barplot(x='category', y='value', data=df)
plt.title('Values by Category')
plt.xlabel('Category')
plt.ylabel('Value')
plt.show()

# Histogram
plt.figure(figsize=(10, 6))
plt.hist(df['value'], bins=20)
plt.title('Distribution of Values')
plt.xlabel('Value')
plt.ylabel('Frequency')
plt.show()

# Scatter plot with regression line
plt.figure(figsize=(10, 6))
sns.regplot(x='feature1', y='feature2', data=df)
plt.title('Relationship Between Features')
plt.xlabel('Feature 1')
plt.ylabel('Feature 2')
plt.show()

# Heatmap for correlation
plt.figure(figsize=(10, 8))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Matrix')
plt.show()
                </pre>
                
                <p>Practice creating these visualizations with your own datasets to gain insights!</p>
                '''
            },
            {
                'title': 'Introduction to Machine Learning',
                'content': '''
                <h3>Getting Started with Machine Learning</h3>
                <p>Machine Learning is a subset of artificial intelligence that provides systems the ability to learn from data and improve from experience without being explicitly programmed.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/gmvvaobm7eQ" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Types of Machine Learning</h4>
                <ul>
                    <li><strong>Supervised Learning:</strong> Learning from labeled data</li>
                    <li><strong>Unsupervised Learning:</strong> Finding patterns in unlabeled data</li>
                    <li><strong>Reinforcement Learning:</strong> Learning through trial and error</li>
                </ul>
                
                <h4>Key Libraries for Machine Learning</h4>
                <ul>
                    <li><strong>Scikit-learn:</strong> For machine learning algorithms</li>
                    <li><strong>TensorFlow:</strong> For deep learning</li>
                    <li><strong>PyTorch:</strong> For deep learning and research</li>
                </ul>
                
                <h4>Simple ML Example: Linear Regression</h4>
                <pre class="code-block">
# Import necessary libraries
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

# Split the data into training and testing sets
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Create and train the model
model = LinearRegression()
model.fit(X_train, y_train)

# Make predictions
y_pred = model.predict(X_test)

# Evaluate the model
mse = mean_squared_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)
print(f"Mean Squared Error: {mse}")
print(f"R² Score: {r2}")
                </pre>
                
                <p>Start your machine learning journey by implementing simple models and gradually moving to more complex ones!</p>
                '''
            }
        ]
    elif "Mobile App" in course.title:
        modules = [
            {
                'title': 'Getting Started with Flutter',
                'content': '''
                <h3>Introduction to Flutter</h3>
                <p>Flutter is Google's UI toolkit for building beautiful, natively compiled applications for mobile, web, and desktop from a single codebase.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/x0uinJvhNxI" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Setting Up Your Development Environment</h4>
                <ol>
                    <li>Install Flutter SDK from <a href="https://flutter.dev/docs/get-started/install" target="_blank">flutter.dev</a></li>
                    <li>Set up an editor (Visual Studio Code or Android Studio recommended)</li>
                    <li>Configure Flutter and Dart plugins</li>
                    <li>Set up an emulator or connect a physical device</li>
                </ol>
                
                <h4>Creating Your First Flutter App</h4>
                <pre class="code-block">
// Create a new Flutter project
flutter create my_app

// Navigate to the project directory
cd my_app

// Run the app
flutter run
                </pre>
                
                <h4>Basic Flutter Structure</h4>
                <pre class="code-block">
import 'package:flutter/material.dart';

void main() {
  runApp(MyApp());
}

class MyApp extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    return MaterialApp(
      title: 'Flutter Demo',
      theme: ThemeData(
        primarySwatch: Colors.blue,
      ),
      home: MyHomePage(title: 'Flutter Demo Home Page'),
    );
  }
}

class MyHomePage extends StatefulWidget {
  MyHomePage({Key key, this.title}) : super(key: key);

  final String title;

  @override
  _MyHomePageState createState() => _MyHomePageState();
}

class _MyHomePageState extends State<MyHomePage> {
  int _counter = 0;

  void _incrementCounter() {
    setState(() {
      _counter++;
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text(widget.title),
      ),
      body: Center(
        child: Column(
          mainAxisAlignment: MainAxisAlignment.center,
          children: <Widget>[
            Text(
              'You have pushed the button this many times:',
            ),
            Text(
              '$_counter',
              style: Theme.of(context).textTheme.headline4,
            ),
          ],
        ),
      ),
      floatingActionButton: FloatingActionButton(
        onPressed: _incrementCounter,
        tooltip: 'Increment',
        child: Icon(Icons.add),
      ),
    );
  }
}
                </pre>
                
                <p>Start by understanding this basic structure and running your first Flutter app!</p>
                '''
            },
            {
                'title': 'Flutter Widgets and UI Elements',
                'content': '''
                <h3>Understanding Flutter Widgets</h3>
                <p>In Flutter, everything is a widget. Widgets are the building blocks of the UI.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/b_sQ9bMltGU" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Types of Widgets</h4>
                <ul>
                    <li><strong>StatelessWidget:</strong> For widgets that don't need to change</li>
                    <li><strong>StatefulWidget:</strong> For widgets that can change their state</li>
                </ul>
                
                <h4>Common Flutter Widgets</h4>
                <ul>
                    <li><strong>Container:</strong> A box for layout and decoration</li>
                    <li><strong>Row and Column:</strong> For horizontal and vertical layouts</li>
                    <li><strong>Text:</strong> For displaying text</li>
                    <li><strong>Image:</strong> For displaying images</li>
                    <li><strong>Button:</strong> Various button types (ElevatedButton, TextButton, etc.)</li>
                    <li><strong>Scaffold:</strong> Basic material design visual layout structure</li>
                    <li><strong>AppBar:</strong> Top app bar with title, actions, etc.</li>
                    <li><strong>ListView:</strong> For scrollable lists</li>
                </ul>
                
                <h4>Widget Examples</h4>
                <pre class="code-block">
// Basic Container with styling
Container(
  width: 200,
  height: 200,
  color: Colors.blue,
  child: Center(
    child: Text(
      'Hello Flutter',
      style: TextStyle(
        color: Colors.white,
        fontSize: 24,
      ),
    ),
  ),
)

// Row with multiple children
Row(
  mainAxisAlignment: MainAxisAlignment.spaceEvenly,
  children: <Widget>[
    Icon(Icons.star, color: Colors.yellow),
    Icon(Icons.star, color: Colors.yellow),
    Icon(Icons.star, color: Colors.yellow),
    Icon(Icons.star_border, color: Colors.grey),
    Icon(Icons.star_border, color: Colors.grey),
  ],
)

// Column with different alignments
Column(
  crossAxisAlignment: CrossAxisAlignment.start,
  children: <Widget>[
    Text('Title', style: TextStyle(fontSize: 24, fontWeight: FontWeight.bold)),
    Text('Subtitle', style: TextStyle(fontSize: 18)),
    SizedBox(height: 10),
    Text('Description goes here...'),
  ],
)

// Simple Card widget
Card(
  elevation: 4,
  child: Padding(
    padding: EdgeInsets.all(16),
    child: Column(
      children: <Widget>[
        Image.network('https://via.placeholder.com/150'),
        SizedBox(height: 10),
        Text('Card Title'),
        Text('Card description text here'),
      ],
    ),
  ),
)
                </pre>
                
                <p>Experiment with different widgets to create beautiful and responsive UIs!</p>
                '''
            },
            {
                'title': 'App Navigation and State Management',
                'content': '''
                <h3>Navigation in Flutter</h3>
                <p>Navigation allows users to move between different screens or pages in your app.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/JWuXj0BY_s4" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Basic Navigation</h4>
                <pre class="code-block">
// Navigate to a new screen
Navigator.push(
  context,
  MaterialPageRoute(builder: (context) => SecondScreen()),
);

// Navigate back
Navigator.pop(context);

// Replace current screen
Navigator.pushReplacement(
  context,
  MaterialPageRoute(builder: (context) => NewScreen()),
);

// Clear navigation stack and show a screen
Navigator.pushAndRemoveUntil(
  context,
  MaterialPageRoute(builder: (context) => HomeScreen()),
  (route) => false,
);
                </pre>
                
                <h4>Named Routes</h4>
                <pre class="code-block">
// Define routes in MaterialApp
MaterialApp(
  routes: {
    '/': (context) => HomeScreen(),
    '/details': (context) => DetailsScreen(),
    '/settings': (context) => SettingsScreen(),
  },
);

// Navigate using named routes
Navigator.pushNamed(context, '/details');
                </pre>
                
                <h3>State Management</h3>
                <p>State management is crucial for creating dynamic apps that respond to user interactions and data changes.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/CM-Ske7FN7c" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>State Management Options</h4>
                <ul>
                    <li><strong>setState:</strong> Simple state management for individual widgets</li>
                    <li><strong>Provider:</strong> A recommended package for app-wide state management</li>
                    <li><strong>Bloc/Cubit:</strong> For separation of UI and business logic</li>
                    <li><strong>GetX:</strong> A lightweight state management solution</li>
                    <li><strong>Riverpod:</strong> A reactive caching and data-binding framework</li>
                </ul>
                
                <h4>Provider Example</h4>
                <pre class="code-block">
// 1. Define your data model
class Counter {
  int value = 0;
  
  void increment() {
    value++;
  }
}

// 2. Create a ChangeNotifier
class CounterModel extends ChangeNotifier {
  Counter _counter = Counter();
  
  int get count => _counter.value;
  
  void increment() {
    _counter.increment();
    notifyListeners();
  }
}

// 3. Provide the model to the widget tree
void main() {
  runApp(
    ChangeNotifierProvider(
      create: (context) => CounterModel(),
      child: MyApp(),
    ),
  );
}

// 4. Consume the model in your widgets
class CounterWidget extends StatelessWidget {
  @override
  Widget build(BuildContext context) {
    // Listen to the model
    final counter = Provider.of<CounterModel>(context);
    
    return Column(
      children: [
        Text('Count: ${counter.count}'),
        ElevatedButton(
          onPressed: () => counter.increment(),
          child: Text('Increment'),
        ),
      ],
    );
  }
}
                </pre>
                
                <p>Master navigation and state management to create responsive, interactive apps!</p>
                '''
            }
        ]
    elif "JavaScript" in course.title:
        modules = [
            {
                'title': 'JavaScript Closures and Scope',
                'content': '''
                <h3>Understanding Closures and Scope in JavaScript</h3>
                <p>Closures and scope are fundamental concepts in JavaScript that impact how your code behaves and accesses variables.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/3a0I8ICR1Vg" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>JavaScript Scope</h4>
                <p>Scope determines the accessibility of variables in your code:</p>
                <ul>
                    <li><strong>Global Scope:</strong> Variables declared outside any function</li>
                    <li><strong>Function Scope:</strong> Variables declared within a function</li>
                    <li><strong>Block Scope:</strong> Variables declared within a block (using let and const)</li>
                </ul>
                
                <h4>Scope Examples</h4>
                <pre class="code-block">
// Global scope
const globalVar = "I'm global";

function exampleFunction() {
  // Function scope
  const functionVar = "I'm in a function";
  
  if (true) {
    // Block scope
    let blockVar = "I'm in a block";
    console.log(globalVar);      // Accessible
    console.log(functionVar);    // Accessible
    console.log(blockVar);       // Accessible
  }
  
  console.log(globalVar);        // Accessible
  console.log(functionVar);      // Accessible
  console.log(blockVar);         // ERROR: Not accessible
}

console.log(globalVar);          // Accessible
console.log(functionVar);        // ERROR: Not accessible
console.log(blockVar);           // ERROR: Not accessible
                </pre>
                
                <h4>JavaScript Closures</h4>
                <p>A closure is a function that remembers its outer variables and can access them:</p>
                
                <pre class="code-block">
function createCounter() {
  let count = 0;  // Private variable
  
  return function() {
    count += 1;   // Accesses the outer variable
    return count;
  };
}

const counter = createCounter();
console.log(counter());  // 1
console.log(counter());  // 2
console.log(counter());  // 3

// The 'count' variable is not accessible directly
// but the returned function can access and modify it
                </pre>
                
                <h4>Practical Uses of Closures</h4>
                <ul>
                    <li>Data encapsulation and privacy</li>
                    <li>Function factories</li>
                    <li>Module pattern</li>
                    <li>Callbacks with preserved data</li>
                </ul>
                
                <pre class="code-block">
// Function factory example
function createMultiplier(factor) {
  return function(number) {
    return number * factor;
  };
}

const double = createMultiplier(2);
const triple = createMultiplier(3);

console.log(double(5));  // 10
console.log(triple(5));  // 15
                </pre>
                
                <p>Understanding closures and scope is essential for writing clean, efficient JavaScript code!</p>
                '''
            },
            {
                'title': 'Asynchronous JavaScript',
                'content': '''
                <h3>Mastering Asynchronous JavaScript</h3>
                <p>Asynchronous programming is crucial for handling operations that take time to complete, like API calls or file operations, without blocking the main thread.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/PoRJizFvM7s" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Callbacks</h4>
                <p>The traditional way of handling asynchronous operations:</p>
                <pre class="code-block">
function fetchData(callback) {
  setTimeout(() => {
    const data = { id: 1, name: 'User' };
    callback(null, data);  // First param is error, second is data
  }, 1000);
}

fetchData((error, data) => {
  if (error) {
    console.error('Error:', error);
  } else {
    console.log('Data:', data);
  }
});
                </pre>
                
                <h4>Promises</h4>
                <p>Promises provide a cleaner way to handle asynchronous operations:</p>
                <pre class="code-block">
function fetchData() {
  return new Promise((resolve, reject) => {
    setTimeout(() => {
      const data = { id: 1, name: 'User' };
      // Simulate success
      resolve(data);
      
      // Or simulate error
      // reject(new Error('Failed to fetch data'));
    }, 1000);
  });
}

fetchData()
  .then(data => {
    console.log('Data:', data);
    return processData(data);
  })
  .then(processedData => {
    console.log('Processed:', processedData);
  })
  .catch(error => {
    console.error('Error:', error);
  });
                </pre>
                
                <h4>Async/Await</h4>
                <p>Built on promises, async/await provides even more readable asynchronous code:</p>
                <pre class="code-block">
async function getData() {
  try {
    const data = await fetchData();
    console.log('Data:', data);
    
    const processedData = await processData(data);
    console.log('Processed:', processedData);
    
    return processedData;
  } catch (error) {
    console.error('Error:', error);
  }
}

// Call the async function
getData().then(result => {
  console.log('Final result:', result);
});
                </pre>
                
                <h4>Practical Example: Fetching API Data</h4>
                <pre class="code-block">
// Using fetch with async/await
async function fetchUserData(userId) {
  try {
    const response = await fetch(`https://api.example.com/users/${userId}`);
    
    if (!response.ok) {
      throw new Error(`HTTP error! Status: ${response.status}`);
    }
    
    const userData = await response.json();
    return userData;
  } catch (error) {
    console.error('Fetching user data failed:', error);
    throw error;
  }
}

// Usage
async function displayUserProfile() {
  try {
    const userData = await fetchUserData(123);
    
    document.getElementById('username').textContent = userData.name;
    document.getElementById('email').textContent = userData.email;
    
    // Fetch related data
    const userPosts = await fetchUserPosts(userData.id);
    displayPosts(userPosts);
  } catch (error) {
    document.getElementById('error-message').textContent = 'Failed to load user profile';
  }
}
                </pre>
                
                <p>Master these asynchronous patterns to build responsive, non-blocking JavaScript applications!</p>
                '''
            },
            {
                'title': 'Functional Programming in JavaScript',
                'content': '''
                <h3>Functional Programming Concepts</h3>
                <p>Functional programming is a programming paradigm that treats computation as the evaluation of mathematical functions and avoids changing state and mutable data.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/e-5obm1G_FY" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Core Principles of Functional Programming</h4>
                <ul>
                    <li><strong>Pure Functions:</strong> Functions that always return the same result for the same arguments and have no side effects</li>
                    <li><strong>Immutability:</strong> Not changing data after it's created</li>
                    <li><strong>Function Composition:</strong> Building complex functions by combining simpler functions</li>
                    <li><strong>First-class Functions:</strong> Functions can be assigned to variables, passed as arguments, and returned from other functions</li>
                </ul>
                
                <h4>Pure Functions</h4>
                <pre class="code-block">
// Impure function (depends on external state)
let counter = 0;
function incrementCounter() {
  counter++;
  return counter;
}

// Pure function
function add(a, b) {
  return a + b;
}
                </pre>
                
                <h4>Higher-Order Functions</h4>
                <p>Functions that take functions as arguments or return functions:</p>
                <pre class="code-block">
// Function that takes a function as an argument
function map(array, fn) {
  const result = [];
  for (let i = 0; i < array.length; i++) {
    result.push(fn(array[i]));
  }
  return result;
}

// Usage
const numbers = [1, 2, 3, 4];
const doubled = map(numbers, x => x * 2);
console.log(doubled);  // [2, 4, 6, 8]

// Array methods in JavaScript are higher-order functions
const tripled = numbers.map(x => x * 3);
const evens = numbers.filter(x => x % 2 === 0);
const sum = numbers.reduce((acc, x) => acc + x, 0);
                </pre>
                
                <h4>Function Composition</h4>
                <pre class="code-block">
// Simple functions
const add10 = x => x + 10;
const multiply2 = x => x * 2;
const subtract5 = x => x - 5;

// Composing functions manually
const result = subtract5(multiply2(add10(5)));
console.log(result);  // 5 + 10 = 15, 15 * 2 = 30, 30 - 5 = 25

// Compose utility function
function compose(...fns) {
  return x => fns.reduceRight((acc, fn) => fn(acc), x);
}

const compute = compose(subtract5, multiply2, add10);
console.log(compute(5));  // Same as above: 25
                </pre>
                
                <h4>Immutability</h4>
                <pre class="code-block">
// Mutating an array (avoid this in FP)
const numbers = [1, 2, 3];
numbers.push(4);  // Mutates the original array

// Non-mutating approaches
const original = [1, 2, 3];
const added = [...original, 4];  // Creates a new array with 4 added
const removed = original.filter(x => x !== 2);  // Creates a new array without 2
const modified = original.map(x => x === 2 ? 20 : x);  // Creates a new array with 2 replaced by 20

// Object immutability
const person = { name: 'John', age: 30 };
const updatedPerson = { ...person, age: 31 };  // Creates a new object with age updated
                </pre>
                
                <p>Embrace functional programming to write more predictable, testable, and maintainable JavaScript code!</p>
                '''
            }
        ]
    else:
        # Generic modules for other courses
        modules = [
            {
                'title': 'Introduction to the Course',
                'content': f'''
                <h3>Welcome to {course.title}!</h3>
                <p>This introductory module will give you an overview of what you'll learn in this course and how to get the most out of your learning experience.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/dQw4w9WgXcQ" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Course Objectives</h4>
                <ul>
                    <li>Understand key concepts and terminology</li>
                    <li>Develop practical skills through hands-on exercises</li>
                    <li>Apply your knowledge to real-world scenarios</li>
                    <li>Build a portfolio of projects to showcase your skills</li>
                </ul>
                
                <h4>How to Succeed in This Course</h4>
                <ol>
                    <li>Consistently engage with the course material</li>
                    <li>Complete all assignments and practice exercises</li>
                    <li>Participate in discussions and ask questions</li>
                    <li>Apply what you learn to personal projects</li>
                </ol>
                
                <p>We're excited to have you join us on this learning journey!</p>
                '''
            },
            {
                'title': 'Core Concepts and Fundamentals',
                'content': f'''
                <h3>Understanding the Fundamentals</h3>
                <p>This module covers the essential concepts that form the foundation of {course.title}.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/dQw4w9WgXcQ" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Key Terminology</h4>
                <p>Before diving deeper, let's define some important terms:</p>
                <ul>
                    <li><strong>Term 1:</strong> Definition and explanation</li>
                    <li><strong>Term 2:</strong> Definition and explanation</li>
                    <li><strong>Term 3:</strong> Definition and explanation</li>
                </ul>
                
                <h4>Core Principles</h4>
                <p>These principles will guide your understanding throughout the course:</p>
                <ol>
                    <li><strong>Principle 1:</strong> Explanation and examples</li>
                    <li><strong>Principle 2:</strong> Explanation and examples</li>
                    <li><strong>Principle 3:</strong> Explanation and examples</li>
                </ol>
                
                <p>Take time to thoroughly understand these fundamentals as they'll form the basis for everything else you'll learn in this course.</p>
                '''
            },
            {
                'title': 'Practical Applications',
                'content': f'''
                <h3>Applying Your Knowledge</h3>
                <p>In this module, we'll explore practical applications of what you've learned so far in {course.title}.</p>
                
                <div class="video-container mb-4">
                    <iframe width="100%" height="315" src="https://www.youtube.com/embed/dQw4w9WgXcQ" frameborder="0" allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
                </div>
                
                <h4>Case Study 1</h4>
                <p>Let's examine a real-world example:</p>
                <ul>
                    <li>Background information</li>
                    <li>Problem statement</li>
                    <li>Solution approach</li>
                    <li>Results and lessons learned</li>
                </ul>
                
                <h4>Hands-on Exercise</h4>
                <p>Now it's time to practice with a guided exercise:</p>
                <ol>
                    <li>Step 1: Instructions and explanation</li>
                    <li>Step 2: Instructions and explanation</li>
                    <li>Step 3: Instructions and explanation</li>
                    <li>Step 4: Instructions and explanation</li>
                </ol>
                
                <h4>Discussion Questions</h4>
                <ol>
                    <li>How would you apply these concepts in your own work or projects?</li>
                    <li>What challenges might you encounter, and how would you overcome them?</li>
                    <li>Can you think of other scenarios where these principles would be useful?</li>
                </ol>
                
                <p>Remember, the best way to solidify your learning is through practical application!</p>
                '''
            }
        ]
    
    # Add modules to database
    for i, module_data in enumerate(modules):
        module = Module(
            title=module_data['title'],
            content=module_data['content'],
            order=i+1,
            course_id=course.id
        )
        db.session.add(module)
    
    db.session.flush()

def create_assignments_for_course(course):
    """Create appropriate assignments based on the course title"""
    
    assignments = []
    
    if "Python" in course.title:
        assignments = [
            {
                'title': 'Python Basics Quiz',
                'description': '''
                <h3>Python Fundamentals Assessment</h3>
                <p>This quiz tests your understanding of Python basics, including variables, data types, and basic operations.</p>
                
                <h4>Instructions</h4>
                <ol>
                    <li>Answer all questions in a single Python file named <code>python_basics_quiz.py</code></li>
                    <li>Include comments to explain your reasoning</li>
                    <li>Upload your completed file below</li>
                </ol>
                
                <h4>Questions</h4>
                <ol>
                    <li>Declare variables for your name, age, and whether you're a student (boolean). Print them with appropriate labels.</li>
                    <li>Create a list of your favorite foods. Add an item, remove an item, and sort the list. Print each step.</li>
                    <li>Write a function that calculates the area of a circle given its radius. Test it with radius values of 3, 7, and 10.</li>
                    <li>Create a dictionary of 3 people with their names and ages. Print only the names of people over 30.</li>
                    <li>Write a loop that prints all even numbers from 1 to 20.</li>
                </ol>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=7),
                'points': 100
            },
            {
                'title': 'Simple Calculator Project',
                'description': '''
                <h3>Building a Python Calculator</h3>
                <p>In this project, you'll create a simple calculator program that performs basic arithmetic operations.</p>
                
                <h4>Requirements</h4>
                <ul>
                    <li>Your calculator should support addition, subtraction, multiplication, and division</li>
                    <li>It should handle decimal numbers</li>
                    <li>It should include error handling for invalid inputs and division by zero</li>
                    <li>The calculator should run in a loop until the user chooses to exit</li>
                    <li>The code should be well-commented and follow good programming practices</li>
                </ul>
                
                <h4>Example Interface</h4>
                <pre class="code-block">
Simple Calculator
----------------
1. Addition
2. Subtraction
3. Multiplication
4. Division
5. Exit

Enter choice (1-5): 1
Enter first number: 5
Enter second number: 7
Result: 5 + 7 = 12

Enter choice (1-5): 4
Enter first number: 10
Enter second number: 0
Error: Cannot divide by zero!
                </pre>
                
                <h4>Submission Instructions</h4>
                <p>Submit a single Python file named <code>calculator.py</code> containing your calculator program.</p>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Functionality: 40%</li>
                    <li>Error handling: 20%</li>
                    <li>Code organization and comments: 20%</li>
                    <li>User interface: 20%</li>
                </ul>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=14),
                'points': 150
            }
        ]
    elif "Web Development" in course.title:
        assignments = [
            {
                'title': 'Personal Portfolio Website',
                'description': '''
                <h3>Build Your Portfolio Website</h3>
                <p>Create a personal portfolio website to showcase your projects and skills.</p>
                
                <h4>Requirements</h4>
                <ul>
                    <li>Responsive design that works on mobile, tablet, and desktop</li>
                    <li>At least 4 sections: Home/About, Skills, Projects, and Contact</li>
                    <li>Navigation menu with smooth scrolling to sections</li>
                    <li>At least one form with proper validation (e.g., contact form)</li>
                    <li>Use of CSS animations or transitions for visual interest</li>
                    <li>Properly formatted HTML with semantic tags</li>
                    <li>CSS organization using either a preprocessor or logical file structure</li>
                    <li>At least one interactive element using JavaScript</li>
                </ul>
                
                <h4>Technologies</h4>
                <ul>
                    <li>HTML5</li>
                    <li>CSS3 (or SASS/SCSS)</li>
                    <li>JavaScript</li>
                    <li>Optional: CSS framework like Bootstrap or Tailwind</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Design and visual appeal: 25%</li>
                    <li>Code quality and organization: 25%</li>
                    <li>Responsiveness: 20%</li>
                    <li>Functionality and interactivity: 20%</li>
                    <li>Creativity and originality: 10%</li>
                </ul>
                
                <h4>Submission Instructions</h4>
                <p>Submit a ZIP file containing all your project files or a link to a GitHub repository.</p>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=21),
                'points': 200
            },
            {
                'title': 'Interactive JavaScript Quiz',
                'description': '''
                <h3>Create an Interactive Quiz Application</h3>
                <p>Build a web-based quiz application using HTML, CSS, and JavaScript.</p>
                
                <div class="mb-4">
                    <div class="alert alert-info">
                        <i class="fas fa-lightbulb me-2"></i> This project will test your DOM manipulation and event handling skills.
                    </div>
                </div>
                
                <h4>Requirements</h4>
                <ul>
                    <li>At least 10 questions with multiple-choice answers</li>
                    <li>Score tracking and display</li>
                    <li>Timer functionality (optional for bonus points)</li>
                    <li>Immediate feedback for correct/incorrect answers</li>
                    <li>Results page showing final score and option to restart</li>
                    <li>Responsive design that works on different screen sizes</li>
                    <li>Appealing visual design with CSS</li>
                </ul>
                
                <h4>Technical Requirements</h4>
                <ul>
                    <li>Use vanilla JavaScript (no frameworks/libraries)</li>
                    <li>Store questions in a JavaScript array of objects</li>
                    <li>Use event listeners for user interactions</li>
                    <li>Dynamically update the DOM based on user choices</li>
                    <li>Implement proper error handling</li>
                </ul>
                
                <h4>Bonus Features (Extra Points)</h4>
                <ul>
                    <li>Progress indicator showing current question number</li>
                    <li>Ability to review answers at the end</li>
                    <li>Local storage to save highest scores</li>
                    <li>Different categories of questions</li>
                    <li>Difficulty levels</li>
                </ul>
                
                <h4>Submission Instructions</h4>
                <p>Submit all HTML, CSS, and JavaScript files in a ZIP folder or provide a GitHub repository link.</p>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=10),
                'points': 150
            }
        ]
    elif "Data Science" in course.title:
        assignments = [
            {
                'title': 'Exploratory Data Analysis Project',
                'description': '''
                <h3>Exploratory Data Analysis with Python</h3>
                <p>In this assignment, you will perform a comprehensive exploratory data analysis (EDA) on a real-world dataset.</p>
                
                <h4>Dataset Options (choose one):</h4>
                <ul>
                    <li><a href="https://www.kaggle.com/datasets/kaggle/us-baby-names" target="_blank">US Baby Names</a></li>
                    <li><a href="https://www.kaggle.com/datasets/datasnaek/youtube-new" target="_blank">Trending YouTube Videos</a></li>
                    <li><a href="https://www.kaggle.com/datasets/shivamb/netflix-shows" target="_blank">Netflix Movies and TV Shows</a></li>
                </ul>
                
                <h4>Requirements</h4>
                <ol>
                    <li><strong>Data Cleaning:</strong>
                        <ul>
                            <li>Handle missing values appropriately</li>
                            <li>Fix or remove duplicate entries</li>
                            <li>Address outliers if necessary</li>
                            <li>Format data types correctly</li>
                        </ul>
                    </li>
                    <li><strong>Data Exploration:</strong>
                        <ul>
                            <li>Generate summary statistics</li>
                            <li>Analyze distributions of key variables</li>
                            <li>Identify patterns and relationships</li>
                            <li>Formulate at least 3 research questions and investigate them</li>
                        </ul>
                    </li>
                    <li><strong>Data Visualization:</strong>
                        <ul>
                            <li>Create at least 5 different types of visualizations</li>
                            <li>Include both univariate and multivariate plots</li>
                            <li>Ensure visualizations are properly labeled and formatted</li>
                            <li>Make visualizations informative and insightful</li>
                        </ul>
                    </li>
                    <li><strong>Insights and Conclusions:</strong>
                        <ul>
                            <li>Document key findings from your analysis</li>
                            <li>Support conclusions with data and visualizations</li>
                            <li>Discuss potential limitations of the analysis</li>
                            <li>Suggest potential areas for further investigation</li>
                        </ul>
                    </li>
                </ol>
                
                <h4>Deliverables</h4>
                <ul>
                    <li>Jupyter Notebook containing all code, visualizations, and analysis</li>
                    <li>A brief report (PDF, 2-3 pages) summarizing your findings</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Data cleaning and preprocessing: 20%</li>
                    <li>Depth and breadth of analysis: 30%</li>
                    <li>Quality and relevance of visualizations: 25%</li>
                    <li>Insights and conclusions: 15%</li>
                    <li>Code quality and documentation: 10%</li>
                </ul>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=14),
                'points': 200
            },
            {
                'title': 'Predictive Modeling Challenge',
                'description': '''
                <h3>Building a Predictive Model</h3>
                <p>This assignment challenges you to build a machine learning model to predict outcomes based on a provided dataset.</p>
                
                <h4>Dataset</h4>
                <p>You will be using the <a href="https://www.kaggle.com/datasets/uciml/adult-census-income" target="_blank">Adult Census Income Dataset</a> to predict whether income exceeds $50K/year based on census data.</p>
                
                <h4>Requirements</h4>
                <ol>
                    <li><strong>Data Preparation:</strong>
                        <ul>
                            <li>Split the data into training and testing sets</li>
                            <li>Handle categorical variables appropriately</li>
                            <li>Scale numerical features if necessary</li>
                            <li>Address class imbalance if present</li>
                        </ul>
                    </li>
                    <li><strong>Model Development:</strong>
                        <ul>
                            <li>Implement at least 3 different machine learning algorithms</li>
                            <li>Tune hyperparameters using cross-validation</li>
                            <li>Evaluate models using appropriate metrics</li>
                            <li>Explain your choice of evaluation metrics</li>
                        </ul>
                    </li>
                    <li><strong>Feature Engineering and Selection:</strong>
                        <ul>
                            <li>Create new features that might improve model performance</li>
                            <li>Perform feature selection to identify important predictors</li>
                            <li>Analyze feature importance for your best model</li>
                        </ul>
                    </li>
                    <li><strong>Model Interpretation:</strong>
                        <ul>
                            <li>Explain the predictions of your best-performing model</li>
                            <li>Discuss the relationship between features and target</li>
                            <li>Address any ethical considerations related to your model</li>
                        </ul>
                    </li>
                </ol>
                
                <h4>Deliverables</h4>
                <ul>
                    <li>Jupyter Notebook with complete code and documentation</li>
                    <li>A report (3-4 pages) describing your approach, results, and insights</li>
                    <li>Final trained model file(s)</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Data preparation and preprocessing: 20%</li>
                    <li>Model implementation and tuning: 30%</li>
                    <li>Feature engineering and selection: 20%</li>
                    <li>Model interpretation and insights: 20%</li>
                    <li>Code quality and documentation: 10%</li>
                </ul>
                
                <div class="alert alert-info">
                    <strong>Tip:</strong> Focus on demonstrating your understanding of machine learning concepts rather than simply achieving the highest possible accuracy.
                </div>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=21),
                'points': 250
            }
        ]
    elif "Mobile App" in course.title:
        assignments = [
            {
                'title': 'Flutter UI Challenge',
                'description': '''
                <h3>Flutter UI Design Challenge</h3>
                <p>Create a polished, responsive UI for a mobile application using Flutter.</p>
                
                <h4>Challenge Description</h4>
                <p>For this assignment, you will implement a high-fidelity UI design for an e-commerce app. Your implementation should focus on creating a pixel-perfect, responsive interface with smooth animations.</p>
                
                <h4>Required Screens</h4>
                <ol>
                    <li><strong>Home Page:</strong> Featuring categories, featured products, and a search bar</li>
                    <li><strong>Product Details:</strong> With image gallery, description, price, and add to cart button</li>
                    <li><strong>Shopping Cart:</strong> Showing selected items, quantities, and checkout button</li>
                    <li><strong>User Profile:</strong> With user information and settings</li>
                </ol>
                
                <h4>Technical Requirements</h4>
                <ul>
                    <li>Implement custom widgets instead of using pre-built solutions</li>
                    <li>Create smooth transitions and animations between screens</li>
                    <li>Ensure the UI is responsive on different screen sizes</li>
                    <li>Use proper widget composition and code organization</li>
                    <li>Implement at least one custom painter for unique visual elements</li>
                    <li>Use theme data to maintain consistent styling</li>
                </ul>
                
                <h4>Data</h4>
                <p>You should create mock data for products, user information, etc. No backend integration is required.</p>
                
                <h4>Bonus Features (for extra points)</h4>
                <ul>
                    <li>Dark mode support</li>
                    <li>Localization (support for at least two languages)</li>
                    <li>Accessibility features</li>
                    <li>Creative custom animations</li>
                </ul>
                
                <h4>Submission Instructions</h4>
                <p>Submit a GitHub repository link containing your Flutter project. Include a README file with:</p>
                <ul>
                    <li>Screenshots of all implemented screens</li>
                    <li>Instructions for running the project</li>
                    <li>A brief explanation of your design decisions</li>
                    <li>Any challenges you faced and how you overcame them</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Visual quality and fidelity: 30%</li>
                    <li>Code quality and organization: 30%</li>
                    <li>Animations and transitions: 20%</li>
                    <li>Responsiveness: 10%</li>
                    <li>Creativity and additional features: 10%</li>
                </ul>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=14),
                'points': 150
            },
            {
                'title': 'Todo List App',
                'description': '''
                <h3>Flutter Todo List Application</h3>
                <p>Build a complete Todo List application with Flutter that includes state management and data persistence.</p>
                
                <h4>Application Features</h4>
                <ul>
                    <li>Create, read, update, and delete (CRUD) todo items</li>
                    <li>Mark todos as complete/incomplete</li>
                    <li>Set priority levels for todos</li>
                    <li>Filter todos by status (all, active, completed)</li>
                    <li>Sort todos by priority, date, or alphabetically</li>
                    <li>Persist todos between app launches</li>
                    <li>Clean and intuitive user interface</li>
                </ul>
                
                <h4>Technical Requirements</h4>
                <ul>
                    <li>Use a state management solution (Provider, Bloc, GetX, or Riverpod)</li>
                    <li>Implement data persistence using either:
                        <ul>
                            <li>SharedPreferences</li>
                            <li>SQLite (using sqflite package)</li>
                            <li>Hive</li>
                        </ul>
                    </li>
                    <li>Follow the Flutter architecture best practices</li>
                    <li>Create reusable widgets</li>
                    <li>Implement proper error handling</li>
                    <li>Include meaningful comments and documentation</li>
                </ul>
                
                <h4>UI Requirements</h4>
                <ul>
                    <li>Clean, intuitive interface</li>
                    <li>Responsive design that works on various screen sizes</li>
                    <li>Appropriate feedback for user actions (loading indicators, error messages)</li>
                    <li>Animations for list changes and transitions</li>
                    <li>Consistent theming and styling</li>
                </ul>
                
                <h4>Bonus Features</h4>
                <ul>
                    <li>Due dates for todos with reminder notifications</li>
                    <li>Categories or tags for todos</li>
                    <li>Search functionality</li>
                    <li>Dark mode support</li>
                    <li>Unit and widget tests</li>
                </ul>
                
                <h4>Submission Requirements</h4>
                <p>Submit a GitHub repository containing:</p>
                <ul>
                    <li>Complete source code</li>
                    <li>A README with:
                        <ul>
                            <li>Screenshots of the app</li>
                            <li>Installation instructions</li>
                            <li>Description of the architecture and state management approach</li>
                            <li>Explanation of data persistence implementation</li>
                            <li>Any additional features implemented</li>
                        </ul>
                    </li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Functionality and feature completeness: 30%</li>
                    <li>Code quality and architecture: 25%</li>
                    <li>State management implementation: 20%</li>
                    <li>UI/UX design and responsiveness: 15%</li>
                    <li>Data persistence implementation: 10%</li>
                    <li>Bonus features: Up to 15% extra</li>
                </ul>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=21),
                'points': 200
            }
        ]
    elif "JavaScript" in course.title:
        assignments = [
            {
                'title': 'Advanced JavaScript Concepts Implementation',
                'description': '''
                <h3>Implementing Advanced JavaScript Concepts</h3>
                <p>In this assignment, you will demonstrate your understanding of advanced JavaScript concepts by implementing a series of challenges.</p>
                
                <h4>Part 1: Closures and Private Variables</h4>
                <p>Create a banking module with the following specifications:</p>
                <ul>
                    <li>Use closures to create private variables for account balances</li>
                    <li>Implement methods for deposit, withdraw, and check balance</li>
                    <li>Include validation to prevent overdrafts</li>
                    <li>Create multiple accounts and demonstrate that their data remains private</li>
                </ul>
                
                <h4>Part 2: Prototype Chain and Inheritance</h4>
                <p>Implement a shape hierarchy using prototypal inheritance:</p>
                <ul>
                    <li>Create a base Shape class with area and perimeter methods</li>
                    <li>Extend it with Circle, Rectangle, and Triangle classes</li>
                    <li>Override the methods appropriately for each shape</li>
                    <li>Add a method to the Shape prototype after creating instances and verify it works</li>
                    <li>Demonstrate the prototype chain in action</li>
                </ul>
                
                <h4>Part 3: Asynchronous Programming</h4>
                <p>Create a simulated data fetching application:</p>
                <ul>
                    <li>Implement the same functionality three different ways:
                        <ol>
                            <li>Using callbacks</li>
                            <li>Using Promises</li>
                            <li>Using async/await</li>
                        </ol>
                    </li>
                    <li>Create functions that simulate fetching user data, user posts, and post comments</li>
                    <li>Handle errors appropriately in each implementation</li>
                    <li>Compare the readability and error handling of each approach</li>
                </ul>
                
                <h4>Part 4: Functional Programming</h4>
                <p>Transform data using functional programming principles:</p>
                <ul>
                    <li>Use an array of objects (e.g., products or people)</li>
                    <li>Create functions to filter, map, and reduce the data</li>
                    <li>Implement function composition</li>
                    <li>Use currying for at least one function</li>
                    <li>Ensure pure functions with no side effects</li>
                </ul>
                
                <h4>Submission Requirements</h4>
                <p>Submit a GitHub repository with:</p>
                <ul>
                    <li>Separate JavaScript files for each part</li>
                    <li>A README.md explaining your implementations</li>
                    <li>A demo HTML file that shows your code working</li>
                    <li>Comments explaining your code and demonstrating your understanding</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Correct implementation of each concept: 60%</li>
                    <li>Code organization and quality: 20%</li>
                    <li>Documentation and explanations: 15%</li>
                    <li>Creativity and extra features: 5%</li>
                </ul>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=14),
                'points': 175
            },
            {
                'title': 'Building a JavaScript Framework',
                'description': '''
                <h3>Create Your Own Mini JavaScript Framework</h3>
                <p>In this assignment, you will build a lightweight JavaScript framework or library inspired by existing tools like jQuery, React, or Vue.</p>
                
                <div class="alert alert-info">
                    <i class="fas fa-info-circle me-2"></i> This assignment is designed to deepen your understanding of how popular JavaScript frameworks work under the hood.
                </div>
                
                <h4>Framework Requirements</h4>
                <p>Your framework should include at least three of the following features:</p>
                <ul>
                    <li><strong>DOM Manipulation:</strong> Selector engine and methods to manipulate DOM elements</li>
                    <li><strong>Event Handling:</strong> Methods to attach and manage event listeners</li>
                    <li><strong>AJAX Requests:</strong> Methods to make HTTP requests and handle responses</li>
                    <li><strong>Component System:</strong> A simple component-based architecture</li>
                    <li><strong>Template Engine:</strong> String-based or virtual DOM templates</li>
                    <li><strong>State Management:</strong> A system to manage and update application state</li>
                </ul>
                
                <h4>Technical Requirements</h4>
                <ul>
                    <li>Your framework must be written in vanilla JavaScript (ES6+) without dependencies</li>
                    <li>Include a proper module system (UMD, ES modules, or similar)</li>
                    <li>Implement proper error handling</li>
                    <li>Use appropriate design patterns</li>
                    <li>Include comprehensive documentation for all public APIs</li>
                    <li>Create at least one demo application showcasing your framework</li>
                </ul>
                
                <h4>Architecture and Design</h4>
                <ul>
                    <li>Create a clear, logical architecture</li>
                    <li>Focus on making your API intuitive and easy to use</li>
                    <li>Consider performance implications of your design choices</li>
                    <li>Explain your design decisions in documentation</li>
                </ul>
                
                <h4>Example Usage</h4>
                <p>Your framework might be used like this (example only):</p>
                <pre class="code-block">
// DOM manipulation example
const element = $.find('#myElement');
element.html('New content').addClass('highlight');

// Event handling example
$.on('#myButton', 'click', function() {
  alert('Button clicked!');
});

// Component example
const MyComponent = Component.create({
  template: '<div>{{ message }}</div>',
  data: {
    message: 'Hello, World!'
  },
  methods: {
    updateMessage(newMessage) {
      this.message = newMessage;
    }
  }
});

MyComponent.mount('#app');
                </pre>
                
                <h4>Deliverables</h4>
                <ul>
                    <li>Source code for your framework</li>
                    <li>Comprehensive API documentation</li>
                    <li>At least one demo application</li>
                    <li>A detailed README explaining:
                        <ul>
                            <li>The features of your framework</li>
                            <li>Your design decisions</li>
                            <li>How to use your framework</li>
                            <li>Limitations and potential improvements</li>
                        </ul>
                    </li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Feature implementation: 40%</li>
                    <li>Code quality and architecture: 30%</li>
                    <li>Documentation: 15%</li>
                    <li>Demo application: 15%</li>
                </ul>
                
                <div class="alert alert-warning">
                    <strong>Note:</strong> This is an advanced assignment designed to challenge your JavaScript knowledge. Focus on implementing fewer features well rather than many features poorly.
                </div>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=21),
                'points': 250
            }
        ]
    else:
        # Generic assignments for other courses
        assignments = [
            {
                'title': 'Course Reflection',
                'description': f'''
                <h3>Reflecting on Your Learning Journey</h3>
                <p>This assignment asks you to reflect on what you've learned in the {course.title} course so far.</p>
                
                <h4>Assignment Details</h4>
                <p>Write a comprehensive reflection paper (1000-1500 words) addressing the following points:</p>
                
                <ol>
                    <li><strong>Key Concepts:</strong> Identify and explain the 3-5 most important concepts you've learned in this course.</li>
                    <li><strong>Practical Applications:</strong> Describe how you can apply these concepts in real-world situations or your career.</li>
                    <li><strong>Challenges:</strong> Discuss any challenges you faced in understanding certain topics and how you overcame them.</li>
                    <li><strong>Growth:</strong> Explain how this course has changed your understanding or perspective on the subject.</li>
                    <li><strong>Future Learning:</strong> Identify areas you'd like to explore further based on what you've learned.</li>
                </ol>
                
                <h4>Requirements</h4>
                <ul>
                    <li>1000-1500 words</li>
                    <li>Proper formatting (headings, paragraphs, etc.)</li>
                    <li>Specific examples to support your points</li>
                    <li>Clear, concise writing</li>
                    <li>Submission as a PDF document</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Depth of reflection: 40%</li>
                    <li>Clarity and organization: 30%</li>
                    <li>Specific examples and details: 20%</li>
                    <li>Writing quality: 10%</li>
                </ul>
                
                <p>This assignment is designed to help you synthesize what you've learned and identify areas for further growth.</p>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=random.randint(7, 21)),
                'points': 100
            },
            {
                'title': 'Final Project Proposal',
                'description': f'''
                <h3>Final Project Proposal for {course.title}</h3>
                <p>This assignment requires you to create a detailed proposal for your final course project.</p>
                
                <h4>Proposal Requirements</h4>
                <p>Your proposal should include the following sections:</p>
                
                <ol>
                    <li><strong>Project Title and Summary:</strong> A concise description of your project (100-150 words)</li>
                    <li><strong>Problem Statement:</strong> The specific problem or need your project will address</li>
                    <li><strong>Objectives:</strong> 3-5 clear, measurable objectives your project will achieve</li>
                    <li><strong>Methodology:</strong> Your approach to completing the project, including:
                        <ul>
                            <li>Tools and technologies you'll use</li>
                            <li>Data sources (if applicable)</li>
                            <li>Implementation steps</li>
                        </ul>
                    </li>
                    <li><strong>Timeline:</strong> A realistic schedule for completing different phases of your project</li>
                    <li><strong>Expected Outcomes:</strong> The anticipated results and deliverables</li>
                    <li><strong>Evaluation Criteria:</strong> How you'll measure the success of your project</li>
                </ol>
                
                <h4>Format Requirements</h4>
                <ul>
                    <li>2-3 pages (excluding references or appendices)</li>
                    <li>Professional formatting</li>
                    <li>Clear section headings</li>
                    <li>Submitted as a PDF document</li>
                </ul>
                
                <h4>Grading Criteria</h4>
                <ul>
                    <li>Clarity and feasibility of the project: 35%</li>
                    <li>Relevance to course content: 25%</li>
                    <li>Completeness of the proposal: 25%</li>
                    <li>Organization and presentation: 15%</li>
                </ul>
                
                <div class="alert alert-info">
                    <i class="fas fa-info-circle me-2"></i> Your proposal should demonstrate how you'll apply the concepts learned in this course to a practical project.
                </div>
                
                <p>Upon approval of your proposal, you'll move forward with implementing your final project.</p>
                ''',
                'due_date': datetime.utcnow() + timedelta(days=random.randint(10, 25)),
                'points': 150
            }
        ]
    
    # Add assignments to database
    for assignment_data in assignments:
        assignment = Assignment(
            title=assignment_data['title'],
            description=assignment_data['description'],
            course_id=course.id,
            due_date=assignment_data['due_date'],
            points=assignment_data['points']
        )
        db.session.add(assignment)
    
    db.session.flush()

if __name__ == "__main__":
    seed_database()