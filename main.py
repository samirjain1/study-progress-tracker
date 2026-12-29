from datetime import datetime; import json; import time

while True:
    try:
        with open("results.json", "r") as f:
            results = json.load(f)
        break
    except FileNotFoundError:
        results = []
        with open("results.json", "w") as f:
            json.dump(results, f, default=str)

while True:

    print("""STUDY PROGRESS TRACKER
1. Add a result
2. View all results
3. View subject average
4. Exit
5. Clear all results""")

    input_choice = input("Enter your choice (1-5): ")
    if input_choice == "1":
        print("Add a new result.")
        subject = input("Enter the subject name: ")
        topic = input("Enter the topic: ")
        while True:
            try:    
                date_input = input("Enter the date (YYYY-MM-DD): ")
                date = datetime.strptime(date_input, "%Y-%m-%d")
                if date > datetime.today():
                    print("Date cannot be in the future. Please enter a valid date.")
                    time.sleep(1)
                    continue
                else:
                    date = date.strftime("%Y-%m-%d")
                break
            except ValueError:
                print("Invalid date format. Please enter the date in YYYY-MM-DD format.")
                time.sleep(1)
        while True:
            try: 
                score = float(input("Enter the score: "))
                if score < 0 or score > 100:
                    print("Score must be between 0 and 100.")
                    continue   
                break
            except ValueError:
                print("Invalid score. Please enter a valid score (0-100).")
        print(f"Result added: {subject} - {topic}, {score}%, {date}")
        time.sleep(1)
        result = {
            "subject": subject,
            "topic": topic,
            "score": score,
            "date": date
        }
        results.append(result)
        with open("results.json", "w") as f:
            json.dump(results, f, indent=4, default=str)
    elif input_choice == "2":
        print("Displaying all results...")
        time.sleep(1)
        if len(results) == 0:
            print("No results to display.")
        else:
            for result in results:
                print(f"Result: {result['subject']} - {result['topic']}, {result['score']}%, {result['date']}")
                time.sleep(0.75)
    elif input_choice == "3":
        subject_choice = input("Enter the subject name: ")
        subject_results = [result for result in results if result['subject'].lower() == subject_choice.lower()]
        if len(subject_results) == 0:
            print(f"No results found for subject: {subject_choice}")
            time.sleep(1)
        else:
            totalscore = sum(result['score'] for result in subject_results)
            average = totalscore / len(subject_results)
            print(f"Subject average for {subject_choice}: {average}%")
            time.sleep(1)
    elif input_choice == "4":
        print("Exiting the program.")
        break
    elif input_choice == "5":
        print("Clearing all results...")
        time.sleep(1)
        results.clear()
        with open("results.json", "w") as f:
            json.dump(results, f, indent=4, default=str)
    else:
        print("Invalid choice. Please enter a number between 1 and 5.")
