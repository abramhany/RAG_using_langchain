from app.rag import rag
while True:
    
    query = input("enter your message press q to quit")
    if query.lower() == 'q':
        break
    output = rag(query)
    print(output)