from django.shortcuts import render, redirect
from .firebase import db
from datetime import datetime

def dashboard_view(request):
    # TASK 3: Handle the Input Form (Saving to Firebase)
    if request.method == "POST":
        name = request.POST.get("name")
        score = int(request.POST.get("score"))
        subject = request.POST.get("subject") # TASK 1
        exam_date = request.POST.get("exam_date") # TASK 1

        data = {
            "name": name,
            "score": score,
            "subject": subject,
            "exam_date": exam_date,
            "created_at": datetime.now()
        }
        db.collection("students").add(data)
        return redirect('dashboard')

    # RETRIEVING DATA:
    docs = db.collection("students").order_by("created_at").stream()
    
    chart_labels = []
    chart_scores = []

    for doc in docs:
        item = doc.to_dict()
        # Combine name and subject for the chart label
        chart_labels.append(f"{item['name']} ({item['subject']})")
        chart_scores.append(item['score'])

    context = {
        "labels": chart_labels,
        "scores": chart_scores,
    }
    return render(request, "dashboard.html", context)