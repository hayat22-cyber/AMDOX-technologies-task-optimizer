
def recommend_task(emotion):
    if emotion in ["Very Positive", "Positive"]:
        return "Assign creative, leadership, or strategic tasks."
    elif emotion == "Neutral":
        return "Assign standard operational tasks."
    elif emotion in ["Negative", "Highly Stressed"]:
        return "Assign light workload and recommend wellness support."
    else:
        return "Monitor employee state."
