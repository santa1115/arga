from src.wordpress_service import WordpressService
import json

def test_wp():
    print("Test WP starting...")
    wp = WordpressService()
    
    # 1. Test Auth
    print("1. Testing Auth...")
    try:
        import requests
        r = requests.get(f"{wp.base_url}/users/me", headers=wp.auth_header)
        print(f"Auth Status: {r.status_code}")
        print(f"Auth Response: {r.text[:200]}")
    except Exception as e:
        print(f"Auth Exception: {e}")

    # 2. Test Create Category
    print("\n2. Testing Create Category 'TestSilo'...")
    cat = wp.create_category("TestSilo")
    if cat:
        print(f"Success! ID: {cat['id']}")
    else:
        print("Failed to create category.")

if __name__ == "__main__":
    test_wp()
