# import the pandas module
import pandas as pd

#unload the health dataset

df = pd.read_csv("health_data.csv")
# print(df)

print("HealthBot: Hi!: I'm a simple bot .Ask me about a symptom or say 'quit' ")


while True:
    #  prompt to get user input
    user_text = input ("\nYou:").lower()

    # print (user_text)

    if user_text == "quit":
        break

    # we need to find a user response on user input
    
    # create a variable for adset it is 
    found_answer = False

    # loop to go thr rhe dataset looking for best response
    for indext,row in df.iterrows():
        #    print(row)
    
        # #get each key word per row
        keywords_list  =  str(row["Keywords"]).split(",")
        #print(keywords_list)
        for word in keywords_list:
            #    create a new clean the word check if they exist in user text 
            clean_word = word.strip().lower()
    
            if clean_word in user_text:
                #print the response found for the key words
                print("HealthBot:",row["Response"])
                #update found ans to true
                found_answer =True

                # stop looking for other responses from other rows
                break
        # stop looking for other responses from other rows
        if found_answer:
            break

    # if no response found tell user we did not understand the request
    if not found_answer:
       print("HealthBot: I don't understand that one.Try asking about fever or diet...")











   