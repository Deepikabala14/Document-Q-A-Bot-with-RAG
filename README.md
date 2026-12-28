\# Bank Card Agreement Assistant



A chatbot that answers questions about 15 US banks' credit card agreements and cites the bank and page. It runs entirely on my own PC with free tools.



\## How it works

1\. Read the text from 16 PDFs, keeping bank and page number

2\. Split it into 1,000-character chunks with 200 overlap

3\. Embed the chunks (all-MiniLM-L6-v2) and store them in Chroma

4\. Search for 20 candidates, then rerank to the best 5

5\. Gemma 3 4B answers from those 5 only, with citations



\## Results

Share of test questions where the right page was in the top 5:



| Method | All banks | Bank selected |

|---|---|---|

| Fixed chunks | 12 of 21 | 18 of 21 |

| Overlapping chunks | 13 of 21 | 17 of 21 |

| Semantic chunks | 11 of 21 | 19 of 21 |

| Overlapping + reranker | YOUR SCORE | YOUR SCORE |



\## What I learned

\- No chunking method clearly won. The differences were only 1 or 2 questions.

\- Choosing the bank first helped more than changing the chunking.

\- Finding the right page doesn't guarantee a right answer.



\## Known limitations

\- Fee tables can be cut in half. Truist's "None" for foreign transactions was missed this way.

\- The model sometimes cites the wrong page, so the app also lists the real sources.

\- 21 questions is a small test set.

\- Follow-up questions don't use the earlier chat.



\## Run it

Install Ollama, then:

```

pip install -r requirements.txt

ollama pull gemma3:4b

python download\_data.py

python store\_chunks.py

streamlit run app.py

```



Agreements come from the CFPB credit card agreement database. This is a learning project, not financial advice.

