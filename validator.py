
from openai import OpenAI

# Your AvalAI API key
client = OpenAI(
    api_key="aa-g40fmTGJtfUM1C73b34C6MCpcTs3CW6VFgjvKN0evAZGF7pv",
    base_url="https://api.avalai.ir/v1"
)

# ==========================================
# List of medical questions (5 True, 5 False)
# ==========================================
test_cases = [
    # True questions
    {
        "question": "Is Levodopa used to treat Parkinson's disease?",
        "correct": "True"
    },
    {
        "question": "Does Parkinson's disease primarily affect the motor system?",
        "correct": "True"
    },
    {
        "question": "Is deep brain stimulation a treatment option for Parkinson's?",
        "correct": "True"
    },
    {
        "question": "Are dopamine agonists used in Parkinson's treatment?",
        "correct": "True"
    },
    {
        "question": "Does exercise help improve symptoms of Parkinson's disease?",
        "correct": "True"
    },
    
    # False questions
    {
        "question": "Is Parkinson's disease caused by a bacterial infection?",
        "correct": "False"
    },
    {
        "question": "Can Parkinson's disease be cured with antibiotics?",
        "correct": "False"
    },
    {
        "question": "Is Parkinson's disease a type of cancer?",
        "correct": "False"
    },
    {
        "question": "Does Levodopa cure Parkinson's disease permanently?",
        "correct": "False"
    },
    {
        "question": "Is Parkinson's disease contagious?",
        "correct": "False"
    }
]

# ==========================================
# Loop to test each question
# ==========================================
print("=" * 60)
print("Starting medical validation process...")
print("=" * 60)

results = []

for idx, case in enumerate(test_cases, 1):
    question = case["question"]
    correct_answer = case["correct"]
    
    # Send question to AI
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": "You are a medical expert. Answer only with 'True' or 'False'."},
                {"role": "user", "content": question}
            ],
            temperature=0.1  # Lower creativity for accurate answer
        )
        
        ai_answer = response.choices[0].message.content.strip()
        
        # Check if AI answer matches correct answer
        if ai_answer.lower() == correct_answer.lower():
            status = "✅ Correct"
        else:
            status = "❌ Error"
        
        # Save result
        results.append({
            "question": question,
            "correct_answer": correct_answer,
            "ai_answer": ai_answer,
            "status": status
        })
        
        # Print result on screen
        print(f"{idx}. {question}")
        print(f"   Correct Answer: {correct_answer} | AI Answer: {ai_answer} | Status: {status}")
        print("-" * 50)
        
    except Exception as e:
        print(f"❌ Error in question {idx}: {e}")

# ==========================================
# Final report
# ==========================================
print("\n" + "=" * 60)
print("Final Validation Report")
print("=" * 60)

total = len(results)
correct_count = sum(1 for r in results if "✅" in r["status"])
accuracy = (correct_count / total) * 100

print(f"Total questions: {total}")
print(f"Correct answers: {correct_count}")
print(f"System accuracy: {accuracy:.2f}%")

if accuracy == 100:
    print("✅ System performed with perfect accuracy.")
else:
    print("⚠️ System needs improvement. Please review results.")