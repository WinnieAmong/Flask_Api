# run.py is what atarts the server. it imports our app and runs it


from app import create_app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)