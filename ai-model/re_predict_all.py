"""
Re-predict all existing feedbacks with the improved model
Gọi Backend API để update database
"""
import requests
import json
from predict import predict_feedback

# Backend API config
BACKEND_URL = "http://localhost:5000/api"

def re_predict_all():
    """Re-predict all feedbacks with improved model"""
    
    print("\n" + "="*70)
    print("Re-predicting All Feedbacks with Improved Model")
    print("="*70)
    
    try:
        # Get all feedbacks from backend
        print("\n[API] Fetching all feedbacks...")
        response = requests.get(f"{BACKEND_URL}/feedbacks?page=1&limit=1000")
        
        if response.status_code != 200:
            print(f"[ERROR] Failed to fetch feedbacks: {response.text}")
            return
        
        data = response.json()
        feedbacks = data.get('data', [])
        total = len(feedbacks)
        
        print(f"[Total] {total} feedbacks found\n")
        
        updated = 0
        errors = 0
        
        # Process each feedback
        for idx, feedback in enumerate(feedbacks, 1):
            try:
                feedback_id = feedback['id']
                title = feedback['title']
                content = feedback['content']
                
                # Combine text
                text = f"{title}. {content}"
                
                # Predict with improved model  
                prediction = predict_feedback(text)
                
                # Get token or use direct update (if authorized)
                token = ""  # Add your token here if needed
                headers = {"Authorization": f"Bearer {token}"} if token else {}
                
                # Update via API
                update_response = requests.patch(
                    f"{BACKEND_URL}/feedbacks/{feedback_id}",
                    json={
                        "category": prediction['category'],
                        "priority": prediction['priority'],
                        "confidence": prediction['confidence'],
                    },
                    headers=headers,
                    timeout=10
                )
                
                if update_response.status_code in [200, 201]:
                    updated += 1
                    if idx % 5 == 0 or idx == total:
                        print(f"  [{idx}/{total}] ✓ Updated - {title[:40]}...")
                        print(f"    → Category: {prediction['category']}")
                        print(f"    → Priority: {prediction['priority']}")
                        print(f"    → Confidence: {prediction['confidence']:.2f}\n")
                else:
                    print(f"  [WARN] Feedback {feedback_id}: API returned {update_response.status_code}")
                    errors += 1
                    
            except Exception as e:
                errors += 1
                print(f"  [ERROR] Feedback {feedback_id}: {str(e)}")
        
        # Summary
        print("\n" + "="*70)
        print("[SUMMARY]")
        print(f"  ✓ Successfully updated: {updated}/{total}")
        print(f"  ✗ Errors: {errors}")
        print("="*70 + "\n")
        
    except requests.exceptions.ConnectionError:
        print("[ERROR] Cannot connect to backend. Make sure it's running on port 5000")
        print("        python app.py")
    except Exception as e:
        print(f"[FATAL ERROR] {e}")

if __name__ == "__main__":
    re_predict_all()

