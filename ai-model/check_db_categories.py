"""
Check what categories are currently stored in database
"""
import requests

BACKEND_URL = "http://localhost:5000/api"

try:
    # Get all feedbacks
    print("\n[API] Fetching feedbacks to check current categories...")
    response = requests.get(f"{BACKEND_URL}/feedbacks?page=1&limit=1000", timeout=5)
    
    if response.status_code != 200:
        print(f"[ERROR] Failed: {response.text}")
        exit(1)
    
    data = response.json()
    feedbacks = data.get('data', [])
    
    # Count categories
    categories = {}
    for fb in feedbacks:
        cat = fb.get('predicted_category', 'NULL')
        categories[cat] = categories.get(cat, 0) + 1
    
    print(f"\n{'='*60}")
    print(f"Current Categories in Database ({len(feedbacks)} feedbacks)")
    print(f"{'='*60}\n")
    
    for cat, count in sorted(categories.items(), key=lambda x: -x[1]):
        pct = (count / len(feedbacks)) * 100 if feedbacks else 0
        print(f"  {cat:25s}: {count:3d} ({pct:5.1f}%)")
    
    print(f"\n{'='*60}\n")
    
except requests.exceptions.ConnectionError:
    print("[ERROR] Cannot connect to backend (port 5000)")
    print("Make sure backend is running: npm run dev")
except Exception as e:
    print(f"[ERROR] {e}")
