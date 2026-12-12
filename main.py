import streamlit as st
from rapid_api import RapidAPI
from wbhook import WbHook

isPublishedWorkflow = True
tennisAPI = RapidAPI(nb_of_players=50)

try:
    #players = ["1. Alexandre Zverev (GER)", "2. Carlos Alcaraz (ESP)", "3. Jannik Sinner (ITA)", "4. Nick Kyrgios (ENG)", "5. HK Adlane"]
    players = tennisAPI.getPlayers()

    st.title("Tennis Player Track")

    #Liste de choix des joueurs
    choice = st.selectbox(
        "Choisissez votre joueur",
        players
    )
    
    player =  str(choice).split(".")[1].split("(")[0].strip()

    #Adresse mail
    email = st.text_input(
        "email",
        placeholder="example@gmail.com"
    )


    jsonParams = {
        "player": player,
        "requester": str(email),
    }

    wbhook = WbHook(params=jsonParams, isPublished=isPublishedWorkflow)

    if st.button("Lancer"):
        
        wbhook.start()

        if wbhook.getStatusCode() == 200:

            data = wbhook.getJsonResponse()
            topics = data["topics"]
            
            st.container().subheader("News for {}".format(player))

            for topic in topics:
                with st.container(border=True):
                    st.subheader(topic["title"])
                    st.caption(f"{topic['category']} - {topic['importance_label']}")
                    st.markdown(f"*{topic['summary']}*")

        else:
            st.error("Unexpected error")
            st.expander("More details").code(wbhook.getJsonResponse())

except Exception as e:
    st.error("Unexpected error")
    st.expander("More details").code(str(e))


    




