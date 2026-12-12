from tools import reading_time, format_apa_citation

# Test Tool 1
print("TEST 1: Reading Time")

result1 = reading_time.invoke({
    "text": "Artificial intelligence is changing education. "
            "Students can use AI tools to improve their learning."
})

print(result1)


# Test Tool 2
print("\nTEST 2: APA Citation")

result2 = format_apa_citation.invoke({
    "author": "Smith, J.",
    "year": 2024,
    "title": "Artificial Intelligence in Education"
})

print(result2)


# Test invalid input
print("\nTEST 3: Invalid Input")

result3 = reading_time.invoke({
    "text": ""
})

print(result3)
