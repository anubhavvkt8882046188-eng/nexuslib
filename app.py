from flask import Flask, render_template, request, redirect, session, url_for

app = Flask(__name__)
app.secret_key = "nexus_enterprise_secret_key"

# --- DSA: NexusLib Core Logic ---
class Node:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.next = None

class LibraryLinkedList:
    def __init__(self):
        self.head = None

    def add_book(self, bid, title, auth):
        """O(1) Insertion at Head"""
        new_node = Node(bid, title, auth)
        new_node.next = self.head
        self.head = new_node

    def delete_book(self, bid):
        """O(n) Deletion of a specific Node"""
        temp = self.head
        prev = None
        if temp is not None and temp.book_id == bid:
            self.head = temp.next
            return
        while temp is not None and temp.book_id != bid:
            prev = temp
            temp = temp.next
        if temp is None: return
        prev.next = temp.next

    def get_count(self):
        """O(n) Traversal to count assets"""
        count = 0
        temp = self.head
        while temp:
            count += 1
            temp = temp.next
        return count

nexus_library = LibraryLinkedList()

# --- ROUTES ---
@app.route('/')
def login_page():
    return render_template('login.html')

@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username').lower()
    password = request.form.get('password')
    
    if username == "admin" and password == "1234":
        session['user'] = username
        return redirect(url_for('dashboard'))
    else:
        return render_template('login.html', error="Access Denied: Invalid Credentials")

@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login_page'))
    
    books = []
    temp = nexus_library.head
    while temp:
        books.append(temp)
        temp = temp.next
    
    return render_template('index.html', 
                           books=books, 
                           count=nexus_library.get_count())

@app.route('/add', methods=['POST'])
def add():
    bid = request.form.get('bid')
    title = request.form.get('title')
    auth = request.form.get('auth')
    nexus_library.add_book(bid, title, auth)
    return redirect(url_for('dashboard'))

@app.route('/delete/<bid>')
def delete(bid):
    nexus_library.delete_book(bid)
    return redirect(url_for('dashboard'))

@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login_page'))

if __name__ == '__main__':
    app.run(host="0.0.0.0", port=10000)