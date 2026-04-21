def add_result(results, user):
    subject = input("subject: ")
    score = input("score: ")

    if user not in result:
        results[user] = []

    results(user).append({"suject": subject, "score": score})
    print("result added successfully!")
    return results

def view_result(results, user):
    if user not in result or len(results[user]) == 0:
        print("no result found")
        return
    print("\nResults for {user}")
    for i,record in enumerate(results[user], 1):
        print(f"{i}.{record['subject']} - {record['score']}")
