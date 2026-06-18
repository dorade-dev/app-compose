from flask import Flask
import redis

app = Flask(__name__)
cache = redis.Redis(host='redis', port=6379)

@app.route('/')
def hello():
    visits = cache.incr('visits')
    return f"""
    <h1>Bienvenue Dorade ! 👋</h1>
    <p>Cette page a été visitée <b>{visits}</b> fois.</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
