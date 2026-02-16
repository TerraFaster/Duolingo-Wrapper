from duolingo import User, Metrics


user = User(
    auth_token="xxxxxx.xxxxxx.xxxxxx", 
    cookie="..."
)

# Send metrics
resp = user.send_metrics(
    Metrics.lessons(1), 
    Metrics.perfect_accuracy_lessons(1), 
    Metrics.eighty_accuracy_lessons(1), 
    Metrics.neinety_accuracy_lessons(1), 
    Metrics.seconds_spent_learning(2 * 60), 
    Metrics.combo_xp(4), 
    Metrics.speak_challenges(0), 
    Metrics.listen_challenges(0), 
    Metrics.five_correct_in_a_row(1), 
    Metrics.ten_correct_in_a_row(1), 
)

# Usually the response always contains "success" message
print(resp.status_code)
