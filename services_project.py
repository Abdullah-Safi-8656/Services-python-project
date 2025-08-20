import pywhatkit as kit
import wikipedia
import random
import pyttsx3
engine = pyttsx3.init()

# 1
def RandomQuots():
    quotes = [
    "🌟 Believe in yourself and all that you are.",
    "🔥 Success is not final, failure is not fatal: it is the courage to continue that counts.",
    "💪 Push yourself, because no one else is going to do it for you.",
    "🕋 Allah is with those who are patient.",
    "🌄 Every morning is a new opportunity. Bismillah!"
    ]

    # Step 2: Pick a random quote
    quote_to_send = random.choice(quotes)

    # Step 3: Define the receiver's phone number (with country code)
    receiver_number = input("Enter The number: ")

    # Step 5: Send the message
    kit.sendwhatmsg_instantly(receiver_number,quote_to_send, wait_time=10, tab_close=True, close_time=6)

    print("✅ Scheduled message successfully! It will be sent in one minute.")




# 2
def WikiPedia():
    query = input("What do you want to know about? ")
    language = input("Select the language: ").lower()


    wikipedia.set_lang(language)

    try:
        info = wikipedia.summary(query, sentences=5) 
        print("\n📘 Here's the info:\n")
        print(info)
    except Exception as e:
        print("❌ Couldn't find information:", e)





#3
def whatsApp_message():
    phone_number = input("Enter the phone number with country code:  ")
    message = input("Enter the message: ")

     
    kit.sendwhatmsg_instantly(phone_number, message, wait_time=10, tab_close=True, close_time=3)
    print("✅ Message sent successfully!")


#4
def Google_search():
    query = input("What do you want to search on Google? ")

    kit.search(query)

    print(f"Searching Google for: {query}")


#5
def YT_search():
    song = input("What do You wan to search on YouTube? : ")


    print(f"🔍 Searching and playing '{song}' on YouTube...")
    kit.playonyt(song)




#6
def Sending_photos():
    phone_number = input("Enter the number, country code must include: ")
   
    caption = input("Enter the caption: ")

    kit.sendwhats_image(receiver=phone_number,  caption=caption, wait_time=15, tab_close=True, close_time=3)






while True:
    print("\nAvailable Services: safi Ai / message / youTube / google / qouts / sending_phothos/ exit")
    user = input("Which service do you want to use? ").lower()

 

    if user == 'ai':
        WikiPedia()

    #WhatsApp message

    elif user == 'message':
        whatsApp_message()

   
    #Google
  
    elif user == 'google':
        Google_search()
        


    #YT_search

    elif user == 'youtube':
        YT_search()


    elif user == 'qouts':
        RandomQuots()

    elif user == 'sending_photos':
        Sending_photos()

    #Exiting the loop

    elif user == 'exit':
        print("👋 Exiting the assistant. Have a great day!")
        engine.say("Exiting the assistant. Have a great day!")
        engine.runAndWait()
        break

    else:
        print("⚠ Unknown service. Please type: wikipedia / message / exit")
        engine.say("Unknown service. Please type: safi Ai / message / exit")
        engine.runAndWait()