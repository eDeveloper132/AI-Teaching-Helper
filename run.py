print("Starting application...")
try:
    from app import create_app
    print("Successfully imported create_app")
except Exception as e:
    print(f"Error importing create_app: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

try:
    app = create_app()
    print("Successfully created app instance")
except Exception as e:
    print(f"Error creating app: {e}")
    import traceback
    traceback.print_exc()
    exit(1)

if __name__ == "__main__":
    print("Running app...")
    try:
        app.run(debug=True)
    except Exception as e:
        print(f"Error running app: {e}")
        import traceback
        traceback.print_exc()
