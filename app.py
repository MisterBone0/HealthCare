from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

# Simple language detection: if Arabic letters exist → Arabic, else English
def detect_language(text):
    arabic_chars = set("ابتثجحخدذرزسشصضطظعغفقكلمنهويى")
    for c in text:
        if c in arabic_chars:
            return "ar"
    return "en"
def analyze(symptoms):
    symptoms_lower = symptoms.lower()
    lang = detect_language(symptoms)

    # Most specific combinations first
    if (("fever" in symptoms_lower and "cough" in symptoms_lower and "fatigue" in symptoms_lower) or
        ("حمى" in symptoms_lower and "سعال" in symptoms_lower and "تعب" in symptoms_lower)):
        if lang == "ar":
            return {
                "level": "متوسط إلى خطير 🟠",
                "score": 7,
                "message": """
وجود الحمى والسعال والتعب يشير إلى عدوى قوية مثل الإنفلونزا.

الجسم يبذل جهداً كبيراً لمحاربة العدوى، مما يسبب التعب.

يجب الراحة التامة، شرب السوائل، ومراقبة الحالة.

إذا ظهرت صعوبة في التنفس، يجب التوجه للطبيب فوراً.
"""
            }
        else:
            return {
                "level": "Moderate to Serious 🟠",
                "score": 7,
                "message": """
The combination of fever, cough, and fatigue suggests a strong infection such as influenza.

The body is actively fighting infection, which leads to fatigue.

Rest, hydration, and monitoring are essential.

Seek medical help if breathing becomes difficult.
"""
            }

    elif (("cough" in symptoms_lower and "chest pain" in symptoms_lower) or
          ("سعال" in symptoms_lower and "ألم في الصدر" in symptoms_lower)):
        if lang == "ar":
            return {
                "level": "خطير 🔴",
                "score": 8,
                "message": """
السعال مع ألم في الصدر قد يشير إلى مشكلة في الرئتين مثل التهاب الشعب الهوائية أو التهاب رئوي.

هذه الحالة قد تكون خطيرة خاصة إذا كانت مصحوبة بصعوبة في التنفس.

يجب مراجعة الطبيب في أقرب وقت.
"""
            }
        else:
            return {
                "level": "Serious 🔴",
                "score": 8,
                "message": """
Cough combined with chest pain may indicate a lung condition such as bronchitis or pneumonia.

This can be serious, especially if breathing becomes difficult.

Medical evaluation is strongly recommended.
"""
            }

    elif (("fever" in symptoms_lower and "cough" in symptoms_lower) or
          ("حمى" in symptoms_lower and "سعال" in symptoms_lower)):
        if lang == "ar":
            return {
                "level": "متوسط 🟡",
                "score": 6,
                "message": """
وجود الحمى مع السعال يشير غالباً إلى عدوى في الجهاز التنفسي، مثل نزلة برد أو إنفلونزا.

تحدث هذه الحالة عندما يصيب فيروس الجهاز التنفسي، مما يؤدي إلى ارتفاع درجة الحرارة وتهيج الشعب الهوائية.

يُنصح بالراحة، وشرب السوائل الدافئة، وتناول أدوية خافضة للحرارة.

إذا استمرت الأعراض أو زادت شدتها، يجب مراجعة الطبيب.
"""
            }
        else:
            return {
                "level": "Moderate 🟡",
                "score": 6,
                "message": """
The combination of fever and cough often indicates a respiratory infection such as a cold or flu.

This occurs when a virus affects the respiratory system, leading to inflammation and elevated temperature.

Rest, hydration, and fever-reducing medications are recommended.

If symptoms persist or worsen, seek medical advice.
"""
            }

    elif (("fever" in symptoms_lower and "headache" in symptoms_lower) or
          ("حمى" in symptoms_lower and "صداع" in symptoms_lower)):
        if lang == "ar":
            return {
                "level": "متوسط 🟡",
                "score": 6,
                "message": """
الحمى مع الصداع قد تشير إلى عدوى فيروسية عامة مثل الإنفلونزا.

الصداع قد يكون ناتجاً عن ارتفاع الحرارة أو الجفاف.

ينصح بالراحة، شرب الماء، واستخدام أدوية لتخفيف الأعراض.

إذا استمرت الحالة أو ساءت، يجب استشارة الطبيب.
"""
            }
        else:
            return {
                "level": "Moderate 🟡",
                "score": 6,
                "message": """
Fever combined with headache may indicate a viral infection such as influenza.

The headache may result from dehydration or the body's response to infection.

Rest, hydration, and symptom relief medications are recommended.

Consult a doctor if symptoms persist or worsen.
"""
            }

    elif (("fatigue" in symptoms_lower and "headache" in symptoms_lower) or
          ("تعب" in symptoms_lower and "صداع" in symptoms_lower)):
        if lang == "ar":
            return {
                "level": "خفيف 🟢",
                "score": 4,
                "message": """
التعب مع الصداع غالباً ما يكون بسبب الإجهاد أو الجفاف أو قلة النوم.

ينصح بالراحة، شرب الماء، والنوم الجيد.

إذا استمرت الأعراض، يُفضل استشارة الطبيب.
"""
            }
        else:
            return {
                "level": "Mild 🟢",
                "score": 4,
                "message": """
Fatigue combined with headache is often caused by stress, dehydration, or lack of sleep.

Rest, hydration, and proper sleep are recommended.

If symptoms persist, consult a doctor.
"""
            }

    # Single symptoms last (checked in order of seriousness)
    elif "chest pain" in symptoms_lower or "ألم في الصدر" in symptoms_lower:
        if lang == "ar":
            return {
                "level": "خطير 🔴",
                "score": 9,
                "message": """
ألم الصدر يُعد من الأعراض الخطيرة التي قد تشير إلى مشاكل في القلب أو الرئتين.

إذا كان مصحوباً بضيق في التنفس أو تعرق أو ألم ينتشر إلى الذراع، يجب التوجه فوراً إلى الطوارئ.

لا يجب تجاهل هذا العرض أو محاولة علاجه في المنزل.
"""
            }
        else:
            return {
                "level": "Serious 🔴",
                "score": 9,
                "message": """
Chest pain is a serious symptom that may indicate heart or lung problems.

If accompanied by shortness of breath or sweating, seek emergency medical care immediately.

Do not ignore or self-treat this symptom.
"""
            }

    elif "cough" in symptoms_lower or "سعال" in symptoms_lower:
        if lang == "ar":
            return {
                "level": "خفيف إلى متوسط 🟡",
                "score": 4,
                "message": """
السعال غالباً ما يكون نتيجة تهيج في الجهاز التنفسي بسبب عدوى أو حساسية.

قد يكون جافاً أو مصحوباً ببلغم، ويستمر لعدة أيام.

يمكن تخفيفه بشرب السوائل الدافئة، وتجنب الهواء البارد، واستخدام أدوية مهدئة للسعال.

إذا استمر لفترة طويلة أو كان شديداً، يُفضل استشارة الطبيب.
"""
            }
        else:
            return {
                "level": "Mild to Moderate 🟡",
                "score": 4,
                "message": """
Cough is usually caused by irritation in the respiratory system due to infection or allergies.

It may be dry or productive and can last for several days.

It can be relieved by warm fluids, avoiding cold air, and using cough medicines.

If it persists or worsens, consult a doctor.
"""
            }

    elif "fever" in symptoms_lower or "حمى" in symptoms_lower:
        if lang == "ar":
            return {
                "level": "متوسط 🟡",
                "score": 5,
                "message": "الحمى علامة على أن الجسم يحارب عدوى. راحة، شرب السوائل، واستخدام خافض حرارة. استشر الطبيب إذا استمرت."
            }
        else:
            return {
                "level": "Moderate 🟡",
                "score": 5,
                "message": "Fever indicates the body is fighting an infection. Rest, hydrate, use fever reducers, and see a doctor if persistent."
            }

    elif "headache" in symptoms_lower or "صداع" in symptoms_lower:
        if lang == "ar":
            return {
                "level": "خفيف 🟢",
                "score": 3,
                "message": "الصداع شائع وقد يكون من التعب أو التوتر أو الجفاف. استرح واشرب ماءً، واستشر الطبيب إذا استمر."
            }
        else:
            return {
                "level": "Mild 🟢",
                "score": 3,
                "message": "Headache is common from fatigue, stress, or dehydration. Rest, hydrate, and see a doctor if persistent."
            }

    elif "fatigue" in symptoms_lower or "تعب" in symptoms_lower:
        if lang == "ar":
            return {
                "level": "خفيف 🟢",
                "score": 3,
                "message": "التعب قد يكون من الإجهاد أو قلة النوم. الراحة والنوم الكافي مفيدان. استشر الطبيب إذا استمر."
            }
        else:
            return {
                "level": "Mild 🟢",
                "score": 3,
                "message": "Fatigue may result from stress or lack of sleep. Rest and proper sleep help. See a doctor if persistent."
            }

    # Default if no symptom matched
    else:
        return {
            "level": "غير محدد ❔" if lang == "ar" else "Unknown ❔",
            "score": 0,
            "message": "عذراً، لم نتمكن من تحديد الأعراض بدقة. يرجى وصف الأعراض بمزيد من التفاصيل." if lang == "ar"
                       else "Sorry, the symptoms could not be identified accurately. Please describe them in more detail."
        }

def calculate_score(symptoms):
    symptoms_lower = symptoms.lower()
    detected_combos = []
    total_score = 0

    # Define symptom combinations with scores (match the analyze() logic)
    combos = [
        (["fever", "cough", "fatigue"], 7),
        (["حمى", "سعال", "تعب"], 7),
        (["cough", "chest pain"], 8),
        (["سعال", "ألم في الصدر"], 8),
        (["fever", "cough"], 6),
        (["حمى", "سعال"], 6),
        (["fever", "headache"], 6),
        (["حمى", "صداع"], 6),
        (["fatigue", "headache"], 4),
        (["تعب", "صداع"], 4)
    ]

    # Check combinations first
    for combo, score in combos:
        if all(symptom in symptoms_lower for symptom in combo):
            total_score += score
            detected_combos.extend(combo)

    # Define single symptoms with their base scores
    single_symptoms = {
        "fever": 3, "headache": 2, "cough": 2, "fatigue": 2, "chest pain": 5,
        "حمى": 3, "صداع": 2, "سعال": 2, "تعب": 2, "ألم في الصدر": 5
    }

    # Add scores for single symptoms not already counted in a combo
    for symptom, score in single_symptoms.items():
        if symptom in symptoms_lower and symptom not in detected_combos:
            total_score += score
            detected_combos.append(symptom)
    return total_score, detected_combos
@app.route("/")
def home():
    return render_template("index.html")

@app.route("/chat", methods=["POST"])
def chat():
    user_message = request.json["message"]
    result = analyze(user_message)
    return jsonify(result)
if __name__ == "__main__":
    app.run(debug=True, use_reloader=False)