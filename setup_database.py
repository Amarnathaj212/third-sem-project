# File: setup_database.py
import psycopg2

def setup_database():
    print("Setting up PostgreSQL database...")
    
    try:
        conn = psycopg2.connect(
            host="localhost",
            database="postgres",
            user="postgres",
            password="root",
            port=5433
        )
        conn.autocommit = True
        cur = conn.cursor()
        
        # Drop existing tables to avoid conflicts
        print("Dropping existing tables (if any)...")
        cur.execute("DROP TABLE IF EXISTS bookings CASCADE;")
        cur.execute("DROP TABLE IF EXISTS vehicles CASCADE;")
        cur.execute("DROP TABLE IF EXISTS users CASCADE;")
        cur.execute("DROP TABLE IF EXISTS seller CASCADE;")
        cur.execute("DROP TABLE IF EXISTS admins CASCADE;")
        print("✅ Dropped existing tables")
        
        # Create tables
        print("Creating tables...")
        
        # Admins table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS admins (
                id SERIAL PRIMARY KEY,
                username VARCHAR(255) UNIQUE NOT NULL,
                password_hash VARCHAR(255) NOT NULL,
                created_at TIMESTAMP NOT NULL
            );
        """)
        print("✅ Created admins table")
        
        # Users table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id SERIAL PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                name VARCHAR(255) NOT NULL,
                phone VARCHAR(10) NOT NULL,
                password VARCHAR(255) NOT NULL
            );
        """)
        print("✅ Created users table")
        
        # Seller table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS seller (
                id SERIAL PRIMARY KEY,
                email VARCHAR(255) UNIQUE NOT NULL,
                name VARCHAR(255) NOT NULL,
                phone VARCHAR(10) NOT NULL,
                password VARCHAR(255) NOT NULL
            );
        """)
        print("✅ Created seller table")
        
        # Vehicles table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS vehicles (
                id SERIAL PRIMARY KEY,
                model VARCHAR(255) NOT NULL,
                year INTEGER NOT NULL,
                registration_number VARCHAR(50) UNIQUE NOT NULL,
                price_per_day NUMERIC(10, 2) NOT NULL,
                place VARCHAR(255) NOT NULL,
                added_by INTEGER NOT NULL REFERENCES seller(id) ON DELETE CASCADE
            );
        """)
        print("✅ Created vehicles table")
        
        # Bookings table
        cur.execute("""
            CREATE TABLE IF NOT EXISTS bookings (
                id SERIAL PRIMARY KEY,
                user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                vehicle_id INTEGER NOT NULL REFERENCES vehicles(id) ON DELETE CASCADE,
                place VARCHAR(255) NOT NULL,
                amount NUMERIC(10, 2) NOT NULL,
                start_date TIMESTAMP NOT NULL,
                end_date TIMESTAMP NOT NULL,
                start_time VARCHAR(10) NOT NULL,
                end_time VARCHAR(10) NOT NULL,
                bill NUMERIC(10, 2) NOT NULL,
                status VARCHAR(50) NOT NULL DEFAULT 'booked'
            );
        """)
        print("✅ Created bookings table")
        
        # Create indexes
        print("\nCreating indexes...")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_vehicles_place ON vehicles(place);")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_bookings_user_id ON bookings(user_id);")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_bookings_vehicle_id ON bookings(vehicle_id);")
        cur.execute("CREATE INDEX IF NOT EXISTS idx_bookings_status ON bookings(status);")
        print("✅ Created indexes")
        
        cur.close()
        conn.close()
        
        print("\n✅✅✅ Database setup complete! All tables created successfully.")
        print("\nYou can now run: python connect_test.py")
        
    except psycopg2.OperationalError as e:
        print(f"\n❌ Connection Error: {e}")
        print("\nTroubleshooting:")
        print("1. Make sure PostgreSQL is running")
        print("2. Verify the port is 5433")
        print("3. Check username is 'postgres' and password is 'root'")
    except Exception as e:
        print(f"\n❌ Error: {e}")

if __name__ == "__main__":
    setup_database()
