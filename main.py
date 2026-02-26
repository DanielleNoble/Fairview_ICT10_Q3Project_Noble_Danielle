Python 
from pyscript import display, document


def Players(e):
   document.getElementById("player_info").innerHTML = ""
   document.getElementById("player_list").innerHTML = ""


   sport = str(document.getElementById("sports").value)
   gender = str(document.querySelector('input[name="Gender"]:checked').value) #This is to clarify which set of players for each sport


   #This is a dictionary containing player names for each sport and gender
   players = {"Basketball" : {"Alfred Taruc","Fil Ayala","Giovanni Escarda","John Vincent Ligas","Mike De Jesus","Kurt Tenorio"},
              "Volleyball_Boys" : {"Victor Gorom","Riso Salapunen","John Vincent Ligas","Alexander Tacan","Kurt Tenorio","Fil Ayala"},
              "Volleyball_Girls" : {"Mary Dead","Audrey Anne Dumaguing","Margaux Ferrer","Aurora Ubana","Martina Cabrillos","Cyrenne Mendez"},
              "Dodgeball_Boys" : {"Victor Gorom","Jake Andes","Giovanni Escarda","Kurt Tenorio","Jake Andes"},
              "Dodgeball_Girls" : {"Mary Dead","Martina Cabrillos","Gabrielle Damondamon","Zion Fabul","Alexi Villanueva","Cyrenne Mendez","Ashley Santos"},
              "Badminton_Boys" : {"Victor Gorom","John Vincent Ligas","Grande"},
              "Badminton_Girls" : {"Alexi Villanueva","Zion Fabul"},
              "Kadang-Kadang_Boys" : {"Victor Gorom","Alexander Tacan","Deray","Tiongson","Grande","John Vincent Ligas","Zales","De Jesus","Kurt Tenorio"},
              "Kadang-Kadang_Girls" : {"Martina Cabrillos","Gabrielle Damondamon","Zion Fabul","Alexi Villanueva","Cyrenne Mendez","Ashley Santos","Marley Manese","Pauline Ecraela","Danielle Noble","Mary Dead"},
              "Tug of War_Boys": {"Alfred Taruc","Riso Salapunen","Zales","De Jesus","Tiongson"},
              "Tug of War_Girls": {"Mary Dead","Danielle Noble","Cyrenne Mendez","Margaux Ferrer","Zion Fabul","Audrey Anne Dumaguing"},
              "Hula Hoop Relay_Boys": {"Victor Gorom","Alexander Tacan","Deray","Tiongson","Grande","Zales","Fil Ayala","Kurt Tenorio","Jake Andes"},
              "Hula Hoop Relay_Girls": {"Aurora Ubana","Gabrielle Damondamon","Martina Cabrillos","Zion Fabul","Alexi Villanueva","Cyrenne Mendez","Ashley Santos","Marley Manese","Pauline Ecraela","Danielle Noble","Margaux Ferrer"}
              }


   # if sport == "Basketball" or gender == "boy":
   #     display(f"The {sport} players:", target="player_info")
   #     for key in players["Basketball"]:
   #         display(key, target="player_list")




   if sport == "Basketball":
       display(f"The {sport} players:", target="player_info")
       for key in players["Basketball"]:
           display(key, target="player_list")
   elif sport == "Volleyball" and gender == "girl":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Volleyball_Girls"]:
           display(key, target="player_list")
   elif sport == "Volleyball" and gender == "boy":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Volleyball_Boys"]:
           display(key, target="player_list")
   elif sport == "Badminton" and gender == "girl":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Badminton_Girls"]:
           display(key, target="player_list")
   elif sport == "Badminton" and gender == "boy":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Badminton_Boys"]:
           display(key, target="player_list")
   elif sport == "Dodgeball" and gender == "girl":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Dodgeball_Girls"]:
           display(key, target="player_list")
   elif sport == "Dodgeball" and gender == "boy":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Dodgeball_Boys"]:
           display(key, target="player_list")
   elif sport == "Kadang-Kadang" and gender == "girl":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Kadang-Kadang_Girls"]:
           display(key, target="player_list")
   elif sport == "Kadang-Kadang" and gender == "boy":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Kadang-Kadang_Boys"]:
           display(key, target="player_list")
   elif sport == "Tug of War" and gender == "girl":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Tug of War_Girls"]:
           display(key, target="player_list")
   elif sport == "Tug of War" and gender == "boy":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Tug of War_Boys"]:
           display(key, target="player_list")
   elif sport == "Hula Hoop Relay" and gender == "girl":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Hula Hoop Relay_Girls"]:
           display(key, target="player_list")
   elif sport == "Hula Hoop Relay" and gender == "boy":
       display(f"The {sport} for {gender} players:", target="player_info")
       for key in players["Hula Hoop Relay_Boys"]:
           display(key, target="player_list")
   else:
       display("No players found for the selected sport and gender.", target="player_info")
       display([], target="player_list")

