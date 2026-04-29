from analyzer import CallAnalyzer


analyzer = CallAnalyzer("calls.csv")

print("- Voice Log Report -")
print("Total Calls:", analyzer.total_calls())
print("Successful Calls:", analyzer.success_calls())
print("Failed Calls:", analyzer.failed_calls())
print("Average Duration:", round(analyzer.average_duration(), 2))
print("Average Quality:", round(analyzer.average_quality(), 2))
print("Worst Server:", analyzer.worst_server())
print("Lowest Quality Country:", analyzer.worst_country())