from load_pages import load_pages

QUESTIONS = [
    {"question": "What is Chase's late payment fee?", "bank": "Chase", "pages": [1], "answer": "Up to $40"},
    {"question": "What is TD Bank's late payment fee?", "bank": "TD Bank", "pages": [6, 11], "answer": "$29 or the minimum payment, then $40"},
    {"question": "When does your account enter interest free period?", "bank": "American Express", "pages": [3], "answer": "when you pay your New Balance as shown on your statement by the Payment Due Date or your account had no previous balance"},
    {"question": "I missed my Citizens payment, what will it cost me?", "bank": "Citizens Bank", "pages": [8, 17], "answer": "$29 the first time, then up to $40"},
    {"question": "What happens the first time I pay my Discover card late?", "bank": "Discover", "pages": [1], "answer": "No late fee the first time, then up to $41"},
    {"question": "What does Amex charge me for buying things abroad?", "bank": "American Express", "pages": [1, 2], "answer": "2.7% of each transaction"},
    {"question": "Will Truist charge me extra when I travel overseas?", "bank": "Truist", "pages": [1], "answer": "No foreign transaction fee"},
    {"question": "How much extra do I pay using my Bank of America card in another country?", "bank": "Bank of America", "pages": [3], "answer": "3% of the transaction"},
    {"question": "What does it cost to take cash out with my Capital One card?", "bank": "Capital One", "pages": [1], "answer": "$5 or 5%, whichever is greater"},
    {"question": "What is the charge for withdrawing cash on my Wells Fargo card?", "bank": "Wells Fargo", "pages": [24], "answer": "$10 or 5%, whichever is greater"},
    {"question": "What will Fifth Third charge me for a cash advance?", "bank": "Fifth Third Bank", "pages": [2, 7], "answer": "$10 or 5%, whichever is greater"},
    {"question": "My payment to PNC bounced, what is the fee?", "bank": "PNC Bank", "pages": [1], "answer": "Up to $38"},
    {"question": "How long do I have to report a mistake on my Wells Fargo statement?", "bank": "Wells Fargo", "pages": [20], "answer": "60 days after it appeared on the statement"},
    {"question": "There is a wrong charge on my Citi bill, how soon must I tell the bank?", "bank": "Citi", "pages": [12], "answer": "Within 60 days after it appeared on the statement"},
    {"question": "Someone stole my U.S. Bank card and used it, do I have to pay?", "bank": "U.S. Bank", "pages": [5], "answer": "No, not liable for unauthorized use"},
    {"question": "Am I responsible for charges I didn't make on my Truist card?", "bank": "Truist", "pages": [11], "answer": "Not for transactions Truist finds unauthorized"},
    {"question": "What is the smallest interest charge on the Amazon store card?", "bank": "Synchrony", "pages": [1], "answer": "$1.50"},
    {"question": "How do I opt out of arbitration with Synchrony?", "bank": "Synchrony", "pages": [5], "answer": "Send a written notice within 45 days of opening the account"},
    {"question": "Can Amex charge me to reopen a cancelled account?", "bank": "American Express", "pages": [10], "answer": "Yes, $25"},
    {"question": "If I overpay my Bank of America card, do I earn interest on the extra?", "bank": "Bank of America", "pages": [7], "answer": "No"},
    {"question": "If I cancel my Discover card, do I still owe the balance?", "bank": "Discover", "pages": [4], "answer": "Yes"},
    {"question": "What is the best pizza in Chicago?", "bank": None, "pages": [], "answer": "Not in the agreements"},
    {"question": "What time does my PNC branch open on Saturday?", "bank": None, "pages": [], "answer": "Not in the agreements"},
    {"question": "What is the best pizza in Chicago?", "bank": None, "pages": [], "answer": "Not in the agreements"},
]

if __name__ == "__main__":
    known = {(p["bank"], p["page"]) for p in load_pages()} #load all pages and it's bank name 
    for q in QUESTIONS: # for all the question in the list
        for page in q["pages"]: # loop through the page numbers for that particular question
            if (q["bank"], page) not in known: # check if the bank and page combination is not in the loaded document
                print("CHECK THIS ONE:", q["question"], "|", q["bank"], "page", page) # print the question and the bank/page combination that is not found
    print("Questions:", len(QUESTIONS)) # print the total number of questions in the list