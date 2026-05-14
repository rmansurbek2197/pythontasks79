class QuizStatisticsAnalyzer:
    def __init__(self, quiz_results):
        self.quiz_results = quiz_results

    def calculate_average_score(self):
        total_score = sum(result['score'] for result in self.quiz_results)
        return total_score / len(self.quiz_results)

    def calculate_passing_rate(self):
        passing_results = [result for result in self.quiz_results if result['score'] >= 50]
        return len(passing_results) / len(self.quiz_results)

    def calculate_highest_score(self):
        return max(result['score'] for result in self.quiz_results)

    def calculate_lowest_score(self):
        return min(result['score'] for result in self.quiz_results)

    def calculate_score_distribution(self):
        score_distribution = {}
        for result in self.quiz_results:
            score = result['score']
            if score in score_distribution:
                score_distribution[score] += 1
            else:
                score_distribution[score] = 1
        return score_distribution

    def print_statistics(self):
        average_score = self.calculate_average_score()
        passing_rate = self.calculate_passing_rate()
        highest_score = self.calculate_highest_score()
        lowest_score = self.calculate_lowest_score()
        score_distribution = self.calculate_score_distribution()
        print(f"O'rtacha ball: {average_score}")
        print(f"Imtiyozli ball: {passing_rate * 100}%")
        print(f"Eng yuqori ball: {highest_score}")
        print(f"Eng past ball: {lowest_score}")
        print("Ball taqsimoti:")
        for score, count in score_distribution.items():
            print(f"{score}: {count}")

quiz_results = [
    {'name': 'John', 'score': 80},
    {'name': 'Alice', 'score': 90},
    {'name': 'Bob', 'score': 70},
    {'name': 'Charlie', 'score': 60},
    {'name': 'David', 'score': 85},
    {'name': 'Eva', 'score': 95},
    {'name': 'Frank', 'score': 75},
    {'name': 'George', 'score': 65},
    {'name': 'Hannah', 'score': 80},
    {'name': 'Isaac', 'score': 70},
]

analyzer = QuizStatisticsAnalyzer(quiz_results)
analyzer.print_statistics()