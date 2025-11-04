# connect_test.py
import psycopg2
from psycopg2.extras import RealDictCursor

def test_connection():
    print("Testing PostgreSQL connection...")
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="postgres",
            user="postgres",
            password="root",
            port=5433
        )
        cur = conn.cursor(cursor_factory=RealDictCursor)
        
        # Test 1: Check connection
        cur.execute("SELECT version();")
        version = cur.fetchone()
        print(f"✅ Connected to: {version['version']}")
        
        # Test 2: Insert a test user
        print("\nTest: Inserting a test user...")
        cur.execute(
            "INSERT INTO users (email, name, phone, password) VALUES (%s, %s, %s, %s) RETURNING id",
            ("test@example.com", "Test User", "9876543210", "testpass123")
        )
        user_id = cur.fetchone()['id']
        conn.commit()
        print(f"✅ User inserted with ID: {user_id}")
        
        # Test 3: Read the test user
        print("\nTest: Reading the test user...")
        cur.execute("SELECT * FROM users WHERE id = %s", (user_id,))
        user = cur.fetchone()
        print(f"✅ User retrieved: {dict(user)}")
        
        # Cleanup
        print("\nCleaning up test data...")
        cur.execute("DELETE FROM users WHERE id = %s", (user_id,))
        conn.commit()
        print("✅ Test data cleaned up")
        
        cur.close()
        conn.close()
        print("\n✅ All tests passed! Database is ready.")
        
    except Exception as e:
        print(f"❌ Connection failed: {e}")

if __name__ == "__main__":
    test_connection()
