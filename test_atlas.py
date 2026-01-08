import socket
import dns.resolver
from pymongo import MongoClient

def test_connection():
    domain = "clusterbidm.dabqxpp.mongodb.net"
    print(f"Testing DNS for {domain}...")
    
    try:
        # 1. Try to resolve SRV record
        print("1. Attempting SRV resolution...")
        srv_records = dns.resolver.resolve(f"_mongodb._tcp.{domain}", "SRV")
        for record in srv_records:
            print(f"   Found SRV: {record.target}:{record.port}")
    except Exception as e:
        print(f"   [FAIL] SRV resolution failed: {e}")

    try:
        # 2. Try to resolve A record
        print("\n2. Attempting standard A record resolution...")
        ip = socket.gethostbyname(domain)
        print(f"   [OK] Resolved to {ip}")
    except Exception as e:
        print(f"   [FAIL] Standard resolution failed: {e}")

    # 3. Try to connect with PyMongo
    uri = "mongodb+srv://ilyas:0336Ilyas111@clusterbidm.dabqxpp.mongodb.net/eduloop?appName=ClusterBidm"
    print(f"\n3. Testing PyMongo connection to {domain}...")
    try:
        client = MongoClient(uri, serverSelectionTimeoutMS=5000)
        # Force a command to check connection
        client.admin.command('ping')
        print("   [OK] Successfully pinged MongoDB Atlas!")
    except Exception as e:
        print(f"   [FAIL] PyMongo connection failed: {e}")

if __name__ == "__main__":
    test_connection()
