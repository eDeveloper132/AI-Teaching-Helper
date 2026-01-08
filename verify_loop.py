import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000/api"

def print_step(msg):
    print(f"\n{'='*50}\n{msg}\n{'='*50}")

def verify_loop():
    # 1. Start Learning (Teach + Test)
    print_step("1. Requesting Topic: Photosynthesis")
    
    try:
        resp = requests.post(f"{BASE_URL}/learn", json={"topic": "Photosynthesis"}, timeout=30)
        resp.raise_for_status()
        data = resp.json()
        
        session_id = data['session_id']
        explanation = data['explanation']
        quiz = data['quiz']
        
        print(f"Session ID: {session_id}")
        print(f"Explanation: {explanation['content'][:100]}...")
        print(f"Quiz Questions: {len(quiz['questions'])}")
        
    except Exception as e:
        print(f"FAILED at Step 1: {e}")
        return

    # 2. Submit Answers (Success Path)
    print_step("2. Submitting Correct Answers (Expect Pass)")
    
    # Construct correct answers
    correct_answers = []
    for q in quiz['questions']:
        correct_answers.append({
            "question_id": q['id'],
            "selected_option_index": q['correct_answer_index']
        })
        
    try:
        resp = requests.post(f"{BASE_URL}/submit", json={
            "session_id": session_id,
            "answers": correct_answers
        }, timeout=30)
        resp.raise_for_status()
        result = resp.json()
        
        print(f"Score: {result['score']}")
        print(f"Passed: {result['passed']}")
        if result['passed']:
            print("✅ SUCCESS: User passed as expected.")
            if result.get('progression_plan'):
                 print(f"Progression: {result['progression_plan']['next_topic']}")
        else:
            print("❌ FAILURE: User failed but should have passed.")

    except Exception as e:
        print(f"FAILED at Step 2: {e}")
        return

    # 3. Trigger Remedial Loop (New Session)
    print_step("3. Starting New Session for Remedial Test")
    
    try:
        resp = requests.post(f"{BASE_URL}/learn", json={"topic": "Quantum Physics"}, timeout=30)
        data = resp.json()
        session_id = data['session_id']
        quiz = data['quiz']
    except Exception as e:
        print(f"FAILED at Step 3 setup: {e}")
        return

    print_step("4. Submitting Incorrect Answers (Expect Fail + Reteach)")
    
    # Construct incorrect answers (always pick index 0, unless it happens to be correct, shift it)
    incorrect_answers = []
    for q in quiz['questions']:
        wrong_index = (q['correct_answer_index'] + 1) % 4
        incorrect_answers.append({
            "question_id": q['id'],
            "selected_option_index": wrong_index
        })

    try:
        resp = requests.post(f"{BASE_URL}/submit", json={
            "session_id": session_id,
            "answers": incorrect_answers
        }, timeout=30)
        resp.raise_for_status()
        result = resp.json()
        
        print(f"Score: {result['score']}")
        print(f"Passed: {result['passed']}")
        
        if not result['passed']:
            print("✅ SUCCESS: User failed as expected.")
            if result.get('remedial_plan'):
                print(f"Remedial Plan Style: {result['remedial_plan']['suggested_style']}")
                print(f"Reteach Content: {result['remedial_plan']['remedial_explanation'][:100]}...")
            else:
                 print("❌ FAILURE: Remedial plan missing.")
        else:
            print("❌ FAILURE: User passed but should have failed.")

    except Exception as e:
        print(f"FAILED at Step 4: {e}")
        return

if __name__ == "__main__":
    verify_loop()
