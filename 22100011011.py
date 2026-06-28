#ibrahim omer yagmahan 22100011011
import csv,random,time
admin = 'admin'
admin_pass = 'Ibrahi_2015M'

def login():
    global admin_pass
    global admin
    while True:
        print("\nLOGGIN MENU")
        print('-'*55)
        user = input("\t\033[36mType in user name for go to the user menu \n\t\t\tOR\n\ttype in admin name for go to the admin menu\033[0m: ")
        password = input("\n\t\033[36mType in your password\033[0m: ")
        if user == admin:
            if password == admin_pass:
                return -1 #eger -1 gelirse admin menusunu gonderirim onun disinda, kacinci kulanici sisteme girdi onu belirtmek icin kayit sirasi gonderecegim(or:0.kisi vs)
            else:
                print(f"\n\n\033[1;33;41m{' '*32}\n{' '*10}Wrong entry!!{' '*9}\n{' '*32}\033[0m\n\n")
                continue
        elif user != admin:
            file = open("22100011011.csv", "r")
            reader = csv.reader(file)
            next(reader)  #ilk satiri atladik
            conter = 0
            for row in reader:
                try:    
                    conter +=0
                    if user == row[1] and password == row[4]:
                        return  conter 
                except IndexError:
                    pass
                conter +=1
            file.close()
            print(f"\n\n\033[1;33;41m{' '*32}\n{' '*10}Wrong entry!!{' '*9}\n{' '*32}\033[0m\n\n")
           
def admin_menu():
    while True:
        print("\n\nADMIN MENU")
        print("-"*44)
        print("\t\033[36m1-)  Add a Player Account     \033[0m")
        print("\t\033[36m2-)  Search a Player Account  \033[0m")  
        print("\t\033[36m3-)  Delete a Player Account  \033[0m")  
        print("\t\033[36m4-)  Edit a Player Account    \033[0m")
        print("\t\033[36m5-)  Messages Form Players    \033[0m")  
        print("\t\033[36m6-)  View Palyer Achievement  \033[0m")  
        print("\t\033[36m7-)  Exit That Program        \033[0m")  
        choice = input("\n\nYour chice(1-7) ----> ") 
        if choice == '1':    
            add_account()
            pass
        elif choice == '2':
            search_account()      
        elif choice == '3':
            delete_player()      
        elif choice == '4':
            edit()       
        elif choice == '5':
            message()       
        elif choice == '6':
            view_palyer_achive()       
        elif choice == '7':
            print("\nLogging out...")
            time.sleep(1)
            print("Have nice day see you soon! +_+\n")  
            break
        else:
            print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n") 

# ekleme
def add_account():
    global admin
    while True:
        players = []
        file = open("22100011011.csv", "r")
        reader = csv.reader(file)
        next(reader)  #ilk satiri atladik
        for row in reader:
            #pass yazdik ama onun yerine bos bir tane printe eklenebilirdi.
            try:
                player = [row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],row[10],row[11],row[12]]
                players.append(player)
            except IndexError:
                pass
        file.close()
        # id olusturma
        pl_id =''
        length = len(pl_id)
        while length !=8:
            pl_id += str(random.randint(1,9))
            length = len(pl_id)
            if length == 8:
                for row in players:
                    if pl_id == row[0]:
                        pl_id =''
                        break    
        gender = input("\n\033[36mWhat's your gender(M/F)\033[0m: ").upper()
        if gender != 'M' and gender != 'F':
            gender = 'NONE'
        control = None  
        # isim olusturma
        while control == None:
            control = True
            new_one = input("\033[36mEnter a user name\033[0m: ")
            if len(new_one) > 25:
                print("length of the name must be less than 25 character!!")
            if new_one == admin:
                print("You can't use this name!!")
                control = None
            for name in players:
                if name[1] == new_one:
                    control = None
                    print("This name has been used!")
        isWrong = True
        while isWrong == True:
            isWrong = False
            try:
                age = int(input("\033[36mHow old are you\033[0m: "))
            except ValueError:
                print("Please enter a number!")
                isWrong = True
        #sifre olusturma
        while control == True:
            password=input("\033[36mType in your password\033[0m: ")
            if not 8 <= len(password)<=12:
                print("\033[1;33;41mYour password long must be between 8 and 12!(inclusive)\033[0m")
                continue
            if password.islower()==True or password.isupper()==True:
                print("\033[1;33;41mYour password must be include one upper an one lower caharecter!\033[0m")
                continue
            if ' ' in password:
                print("\033[1;33;41mYou cannot use space!\033[0m")
                continue
            if password.isalnum()==True:
                print("Y\033[1;33;41mour password must be include one alphenumerice charecter!\033[0m")
                continue
            if password[0] in '123456789' or password[len(password)-1] in '123456789':
                print("\033[1;33;41mPassword cannot be star or end with number!\033[0m")
                continue
            control= None
            for i in range(len(password)-1):
                if password[i]==password[i+1]:
                    print("\033[1;33;41mConsecutive letters cannot be identical!!!\033[0m")
                    control=True
                    break
        new_player = f"{pl_id},{new_one},{gender},{age},{password},0,0,0,0,0,0,0,Thank you for join our family.|None\n"
        file = open("22100011011.csv","a")
        file.write(new_player) 
        file.close()
        print("\n\033[32mThat palyer account has been saved.\033[0m")
        print("\n\n1-)Go to the menu\n2-)Add another one\n")
        choice = input("Your choice ----> ")
        if choice == '1':
            return
        elif choice == '2':
            print()
        else:
            print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
            input("Press enter button for go to the menu!")
            return

# silme
def delete_player():
    while True:
        pl_id = input("\n\033[32mType in id address that you want to delete\033[0m: ")
        player = {}
        file = open("22100011011.csv", "r")
        reader = csv.reader(file)
        first_line = next(reader)  #ilk satiri atladik
        liste_id = []
        for row in reader:
            try:
                ID = row[0]
                player[ID] = {}
                player[ID]["Name"] = row[1]
                player[ID]["Gender"] = row[2]
                player[ID]["Age"] = row[3]
                player[ID]["Password"] = row[4]
                player[ID]["Playing Time"] = row[5]
                player[ID]["Amiral Batti"] = row[6]
                player[ID]["Sayi Tahmin"] = row[7]
                player[ID]["Kelime Oyunu"] = row[8]
                player[ID]["Kelime Turetme"] = row[9]
                player[ID]["Tas-Kagit-Makas"] = row[10]
                player[ID]["Tombala"] = row[11]
                player[ID]["Message Box"] = row[12]
                liste_id.append(ID)
            except IndexError:
                pass
        file.close()
        if pl_id in player:
            print("\n\033[32mId:\033[0m {}\n\033[32mName:\033[0m {}\n\033[32mGander:\033[0m {}".format(pl_id,player[pl_id]["Name"],player[pl_id]["Gender"]))
            print("\033[32mAge:\033[0m {}\n\033[32mPassword:\033[0m {}\n\033[32mPlaying Time:\033[0m {}\n".format(player[pl_id]["Age"],player[pl_id]["Password"],player[pl_id]["Playing Time"]))
            print("\033[1;35;4mGames that played until now:\033[0m\n\033[32m\tAmiral Batti:\033[0m {}\n\033[32m\tSayi Tahmin Oyunu:\033[0m {}".format(player[pl_id]["Amiral Batti"],player[ID]["Sayi Tahmin"]))
            print("\033[32m\tKelime Oyunu:\033[0m {}\n\033[32m\tKelime Turetme:\033[0m {}\n\033[32m\tTas-Kagit-Makas:\033[0m {}\n\033[32m\tTombala:\033[0m {}".format(player[pl_id]["Kelime Oyunu"],player[pl_id]["Kelime Turetme"],player[pl_id]["Tas-Kagit-Makas"],player[pl_id]["Tombala"]))
            liste_id.remove(pl_id)
            #first_line liste veri tipinde onu strin tippine donusturduk.
            first_line = (",".join(first_line))+'\n'
            file = open("22100011011.csv","w")
            file.write(first_line)
            for i_d in liste_id:
                writer1 = "{},{},{},{},{},{},{},".format(i_d,player[i_d]["Name"],player[i_d]["Gender"],player[i_d]["Age"],player[i_d]["Password"],player[i_d]["Playing Time"],player[i_d]["Amiral Batti"])
                writer2 = "{},{},{},{},{},{}".format(player[i_d]["Sayi Tahmin"],player[i_d]["Kelime Oyunu"],player[i_d]["Kelime Turetme"],player[i_d]["Tas-Kagit-Makas"],player[i_d]["Tombala"],player[i_d]["Message Box"])
                writer = writer1 + writer2 + '\n'
                file.write(writer)          
            file.close()
            print("\n\033[36mThat palyer account has been deleted.\033[0m")
            print("\n1-)Delete another player\n2-)Go to the menu ")
            choice = input("\nYour choice ----> ")
            if choice == '1':
                print()
            elif choice == '2':
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                input("Press enter button fo go the menu!")
                return
        else:
            print("\n\n\033[1;33;41m"+" "*50+"\n"+" "*6+"Requested Account could not be found!"+" "*7+"\n"+" "*50+"\033[0m\n\n")
            print("1-)Delete another player\n2-)Go to the menu ")
            choice = input("Your choice ----> ")
            if choice == '1':
                print()
            elif choice == '2':
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                input("Press enter button fo go the menu!")
                return
            
#guncelleme 
def edit():
    while True:
        pl_id = input("\n\033[32mType in id address that you want to search:\033[0m ")
        player = {}
        file = open("22100011011.csv", "r")
        reader = csv.reader(file)
        first_line = next(reader)  #ilk satiri atladik
        liste_id = []
        for row in reader:
            try:
                ID = row[0]
                player[ID] = {}
                player[ID]["Name"] = row[1]
                player[ID]["Gender"] = row[2]
                player[ID]["Age"] = row[3]
                player[ID]["Password"] = row[4]
                player[ID]["Playing Time"] = row[5]
                player[ID]["Amiral Batti"] = row[6]
                player[ID]["Sayi Tahmin"] = row[7]
                player[ID]["Kelime Oyunu"] = row[8]
                player[ID]["Kelime Turetme"] = row[9]
                player[ID]["Tas-Kagit-Makas"] = row[10]
                player[ID]["Tombala"] = row[11]
                player[ID]["Message Box"] = row[12]
                liste_id.append(ID)
            except IndexError:
                pass
        file.close()
        control = True
        if pl_id in player:
            while control:
                print("\n\033[32mThat player has been found it!!\033[0m")
                print("\033[36mNAME\033[0m:{:^15}\n\033[36mAGE\033[0m:{:^16}".format(player[pl_id]["Name"],player[pl_id]["Age"]))
                print("\033[36mGENDER\033[0m:{:^10}\n\033[36mPASSWORD\033[0m:{:^15}".format(player[pl_id]["Gender"],player[pl_id]["Password"]))  
                alter = input("\033[32mWhich information do you want to change(name/age/ect.):\033[0m ").capitalize()
                if alter == 'Name':
                    change = input("\033[32mType in new name:\033[0m ")
                elif alter == 'Age':
                    change = input("\033[32mType in new age:\033[0m ")
                elif alter == 'Gender':
                    change = input("\033[32mType in new gender:\033[0m ")
                elif alter == 'Password':
                    change = input("\033[32mType in new password:\033[0m ")
                else:
                    print("\n\n\033[1;33;41m"+" "*50+"\n"+" "*6+"Requested Account could not be found!"+" "*7+"\n"+" "*50+"\033[0m\n\n")
                    print("1-)Try one more time\n2-)Go to the menu ")
                    choice = input("Your choice ----> ")
                    if choice == '1':
                        continue
                    elif choice == '2':
                        return
                    else:
                        print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                        input("Press enter button fo go the menu!")
                        return
                control = False
            #alter'la neyi degistirecem o kayitli(ornegin name keyi) ve change ile o keyin yeni degerini tutulmustu.
            player[pl_id][alter] = change
            #first_line liste veri tipinde onu strin tippine donusturduk.
            first_line = (",".join(first_line))+'\n'
            file = open("22100011011.csv","w")
            file.write(first_line)
            for i_d in liste_id:
                writer1 = "{},{},{},{},{},{},{},".format(i_d,player[i_d]["Name"],player[i_d]["Gender"],player[i_d]["Age"],player[i_d]["Password"],player[i_d]["Playing Time"],player[i_d]["Amiral Batti"])
                writer2 = "{},{},{},{},{},{}".format(player[i_d]["Sayi Tahmin"],player[i_d]["Kelime Oyunu"],player[i_d]["Kelime Turetme"],player[i_d]["Tas-Kagit-Makas"],player[i_d]["Tombala"],player[i_d]["Message Box"])
                writer = writer1 + writer2 + '\n'
                file.write(writer)          
            file.close()
            print("\n\033[35mThat's player has been edit.\033[0m\n")
            print("1-)Edit another player account\n2-)Go to the menu ")
            choice = input("\nYour choice ----> ")
            if choice == '1':
                print()
            elif choice == '2':
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                input("Press enter button fo go the menu!")
                return
        else:
            print("\n\n\033[1;33;41m"+" "*50+"\n"+" "*6+"Requested Account could not be found!"+" "*7+"\n"+" "*50+"\033[0m\n\n")
            print("1-)Edit another player account\n2-)Go to the menu ")
            choice = input("Your choice ----> ")
            if choice == '1':
                print()
            elif choice == '2':
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                input("Press enter button fo go the menu!")
                return

#arama
def search_account():
    while True:
        pl_id = input("\n\033[36mType in id address that you want to search\033[0m: ")
        player = {}
        file = open("22100011011.csv", "r")
        reader = csv.reader(file)
        next(reader)  #ilk satiri atladik
        for row in reader:
            try:
                ID = row[0]
                player[ID] = {}
                player[ID]["Name"] = row[1]
                player[ID]["Gender"] = row[2]
                player[ID]["Age"] = row[3]
                player[ID]["Password"] = row[4]
                player[ID]["Playing Time"] = row[5]
                player[ID]["Amiral Batti"] = row[6]
                player[ID]["Sayi Tahmin"] = row[7]
                player[ID]["Kelime Oyunu"] = row[8]
                player[ID]["Kelime Turetme"] = row[9]
                player[ID]["Tas-Kagit-Makas"] = row[10]
                player[ID]["Tombala"] = row[11]
                player[ID]["Message Box"] = row[12]
            except IndexError:
                pass
        file.close()
        if pl_id in player:
            print("\n\033[32mId:\033[0m {}\n\033[32mName:\033[0m {}\n\033[32mGander:\033[0m {}".format(pl_id,player[pl_id]["Name"],player[pl_id]["Gender"]))
            print("\033[32mAge:\033[0m {}\n\033[32mPassword:\033[0m {}\n\033[32mPlaying Time:\033[0m {}\n".format(player[pl_id]["Age"],player[pl_id]["Password"],player[pl_id]["Playing Time"]))
            print("\033[1;35;4mGames that played until now:\033[0m\n\033[32m\n\tAmiral Batti:\033[0m {}\n\033[32m\tSayi Tahmin Oyunu:\033[0m {}".format(player[pl_id]["Amiral Batti"],player[ID]["Sayi Tahmin"]))
            print("\033[32m\tKelime Oyunu:\033[0m {}\n\033[32m\tKelime Turetme:\033[0m {}\n\033[32m\tTas-Kagit-Makas:\033[0m {}\n\033[32m\tTombala:\033[0m {}".format(player[pl_id]["Kelime Oyunu"],player[pl_id]["Kelime Turetme"],player[pl_id]["Tas-Kagit-Makas"],player[pl_id]["Tombala"])) 
            print("\n\n1-)Search another player\n2-)Go to the menu ")
            choice = input("\nYour choice ----> ")
            if choice == '1':
                print()
            elif choice == '2':
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                input("Press enter button fo go the menu!")
                return
        else:
            print("\n\n\033[1;33;41m"+" "*50+"\n"+" "*6+"Requested Account could not be found!"+" "*7+"\n"+" "*50+"\033[0m\n\n")
            print("1-)Search another player\n2-)Go to the menu ")
            choice = input("Your choice ----> ")
            if choice == '1':
                print()
            elif choice == '2':
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                input("Press enter button fo go the menu!")
                return

#puan listesi
def view_palyer_achive():
    def length_of_the_colunm(info,is_big):
        """info ve is_big iki liste tipinde bir degiskendir return olarak bu  
           listedeki elemanlari karsilastirp buyuk elemanlari bir listeye ekleyip 
           gonderir."""
        size_of_colunm = []
        for i in range(len(info)):
            if len(info[i])>is_big[i]:
                size_of_colunm.append(len(info[i]))
            else:
                size_of_colunm.append(is_big[i])
        return size_of_colunm
    control = None
    while control == None:
        control = True
        try:
            time = int(input("\nNe kadar zaman oyunda gecirmis kisileri gostermemi istersiniz(dk cinsinden): "))
        except ValueError:
            control = None
            print("Please enter a number!!")

    players = []
    file = open("22100011011.csv", "r")
    reader = csv.reader(file)
    header = next(reader)    
    size = [ len(row) for row in header]
    for row in reader:
        try:
            player = [row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],row[10],row[11]]
            players.append(player)
            size = length_of_the_colunm(player,size)   
        except IndexError:
            print("",end = '')   
    file.close()
    print("\n")
    for i in range(len(header)-4):
        print(f"|\033[1;31;43m{header[i]}"," "*(size[i]-len(header[i])),"\033[0m",end='')
    print("|")
    for player in players:
        for i in range(len(player)-3): 
            if int(player[5])>= time:
                if i == 5:
                    print(f"|\033[1;36;32m{player[i]}","minutes\033[0m", " "*(size[i]-len(player[i])-8),"\033[0m",end='')
                elif  5 < i < 12:
                    print(f"|\033[1;36;32m{player[i]}", "times\033[0m", " "*(size[i]-len(player[i])-6),"\033[0m",end='')
                else:
                    print(f"|\033[1;36;32m{player[i]}\033[0m"," "*(size[i]-len(player[i])),"\033[0m",end='')
            else:
                if i == 5:
                    print(f"|\033[1;36;37m{player[i]}","minutes\033[0m", " "*(size[i]-len(player[i])-8),"\033[0m",end='')
                elif  5 < i < 12:
                    print(f"|\033[1;36;37m{player[i]}", "times\033[0m", " "*(size[i]-len(player[i])-6),"\033[0m",end='')
                else:
                    print(f"|\033[1;36;37m{player[i]}\033[0m"," "*(size[i]-len(player[i])),"\033[0m",end='')
        print('|')
    input("\n\nPress eneter for go to the menu.")

#mesaj
def message():
    players = []
    file = open("22100011011.csv", "r")
    reader = csv.reader(file)
    first_line = next(reader)  #ilk satiri atladik
    first_line = (",".join(first_line))+'\n'
    for row in reader:
        try:
            message = row[12].split("|")                  
            player = [row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],row[10],row[11],message]
            players.append(player)
        except IndexError:
            pass
    file.close()
    while True:
        control = None
        print("\n\n")
        for player in players:
            if player[12][1] != "None" and player[12][0] == "None":
                if control == None:
                    print(f"|\033[1;30;42mID"+" "*6+"\033[0m|\033[1;30;45mNAME"+" "*11+"\033[0m|\033[1;30;46mMESSAGE\033[0m")
                    control = True
                print(f"|\033[1;32;40m{player[0]:^8}\033[0m|\033[1;35;40m{player[1]:^15}\033[0m|\033[1;36;40m{player[12][1]}\033[0m")
        if control != None :
            select = input("\n\n\033[32mDo you want to answer any of them?(Y\\N)\033[0m: ").lower()
            if select == 'y':
                which_one = input("\033[32mPlease type in id address which do you want to reply it\033[0m: ")
                control = None
                for player in players:
                    if which_one == player[0]:
                        control = True
                        mess = input("\n\033[32mType in your reply\033[0m: ")
                        player[12][0] = mess
                        print("\n1-)Reply another one\n2-)Go to the menu ")
                        choice = input("Your choice ----> ")
                        if choice == '1':
                            print()
                        elif choice == '2':
                            file = open("22100011011.csv","w")
                            file.write(first_line)
                            for player in players:
                                mess = ("|".join(player[12]))
                                file.write(f"{player[0]},{player[1]},{player[2]},{player[3]},{player[4]},{player[5]},{player[6]},{player[7]},{player[8]},{player[9]},{player[10]},{player[11]},{mess}\n")
                            return
                        else:
                            print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                            input("Press enter button fo go the menu!")
                            return
                if control == None:
                    print("\n\n\033[1;33;41m"+" "*50+"\n"+" "*6+"Requested Account could not be found!"+" "*7+"\n"+" "*50+"\033[0m\n\n")
                    print("1-)Look one more time\n2-)Go to the menu ")
                    choice = input("Your choice ----> ")
                    if choice == '1':
                        print()
                    elif choice == '2':
                        return
                    else:
                        print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                        input("Press enter button fo go the menu!")
                        return
                else:
                    file = open("22100011011.csv","w")
                    file.write(first_line)
                    for player in players:
                        mess = ("|".join(player[12]))
                        file.write(f"{player[0]},{player[1]},{player[2]},{player[3]},{player[4]},{player[5]},{player[6]},{player[7]},{player[8]},{player[9]},{player[10]},{player[11]},{mess}\n")
            elif select == "n":
                input("Press enter button for go to the menu!")
                return
            else:
                print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                print("1-) Go To The Menu\n2-) Look messages again\n")
                choice = input("Your choice ----> ")
                if choice == '1':
                    return
                elif choice == '2':
                    print(" ")
                else:
                    print("\n\n\033[1;33;41m"," "*32+"\n"+" "*10+"Wrong entry!!"+" "*10+"\n"+" "*32,"\033[0m\n\n")
                    input("\nPress enter button fo go the menu!")
                    return
        else:
            print("\n\n\033[1;33;41m"," "*40+"\n"+" "*10+"There is no message!!"+" "*10+"\n"+" "*40,"\033[0m\n\n")
            input("Press enter button for go to the menu!")           
            return  

#oyunlar ve admine mesaj atma kismi
def user_menu(which_one):
    players = []
    file = open("22100011011.csv", "r")
    reader = csv.reader(file)
    first_line = next(reader)  #ilk satiri atladik
    for row in reader:
        try:
            message = row[12].split("|")                  
            player = [row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],row[10],row[11],message]
            players.append(player)
        except IndexError:
            pass
    file.close()
    before = int(time.time())

    def num_guess():
        secret = random.randint(1, 99)
        guess = 0
        tries = 0
        print("\n\033[32mAHOY! I'm the Dread pirate Abraham, and I have secret!\nIt is a number from 1 to 99,if you find that you will get\nlocation of the my treasure,",end='')
        print(f"sooo I'll give you 6 tries, keep your best.\033[0m\n")
        while guess != secret and tries < 6 :
            try:
                guess = int(input("What's your guesses, matey?: "))
                if guess < secret :
                    print(f"\033[32m{guess} is too low\033[0m -_-")
                elif guess > secret:
                    print(f"\033[32m{guess} is too high, landlubber!\033[0m")
            except ValueError:
                print(f"\033[32m{guess}not a muber matyy but lose one guess pu ha ha\033[0m +_+")
            tries = tries + 1

        if guess == secret :
            print("\n\033[35mAvast! You got it! Found my secret, ye did\033[0m *_*")
            return 1
        else:
            print("\n\033[31mNo more guesses! Better luck next time, matey!\033[0m")
            return 1

    def amiral_batti():
        how_many_time_palayed = 1
        while True:
            kac_br = int(input("\n\033[36mHow many units of playing field do you want?\033[0m: "))
            if kac_br < 10:
                print("\033[31mOur play field must be over ten units!!\033[0m")
                continue
            hidden_battlefield = [['?'] * kac_br for i in range(kac_br)]
            normal_battlefield = [['?'] * kac_br for i in range(kac_br)]
            temp = [()]  # o konumda gemi var mi diye kontrol edecek
            bullet = (len(hidden_battlefield) ** 2) // 3
            trash = []
            for i in range(4, 0, -1):
                yer = ['up', 'down', 'right', 'left']
                pos = ()
                nereye = random.choice(yer)
                control = []
                counter = 0
                if nereye == 'up':
                    while counter != i:
                        if pos in temp or pos[1] > len(hidden_battlefield) - 1:
                            pos = (random.randint(0, kac_br - 1), random.randint(0, kac_br - 1))
                            counter = 0
                            control.clear()
                        else:
                            control.append(pos)
                            counter += 1
                            pos = (pos[0], pos[1] + 1)
                elif nereye == 'down':
                    while counter != i:
                        if pos in temp or pos[1] < 0:
                            pos = (random.randint(0, kac_br - 1), random.randint(0, kac_br - 1))
                            counter = 0
                            control.clear()
                        else:
                            control.append(pos)
                            counter += 1
                            pos = (pos[0], pos[1] - 1)
                elif nereye == 'right':
                    while counter != i:
                        if pos in temp or pos[0] > len(hidden_battlefield) - 1:
                            pos = (random.randint(0, kac_br - 1), random.randint(0, kac_br - 1))
                            counter = 0
                            control.clear()
                        else:
                            control.append(pos)
                            counter += 1
                            pos = (pos[0] + 1, pos[1])
                else:  # sol kaldi.
                    while counter != i:
                        if pos in temp or pos[0] < 0:
                            pos = (random.randint(0, kac_br - 1), random.randint(0, kac_br - 1))
                            counter = 0
                            control.clear()
                        else:
                            control.append(pos)
                            counter += 1
                            pos = (pos[0] - 1, pos[1])

                temp += control  # eger tamammen yerlesirse gemilerin konumunu tutugu yere son konumlerida girecegim.
            temp.remove(
                ())  # sadece donguye girsin diye eklemistik simdi donguden ciktigimiza gore memoriden silmek daha mantikli. silmezsek alta gemiler vurruldugunda dogru mesaj verilmeyebilir .
            print("1.Radar mod\n2.Hidden mod")
            choice = int(input("\nYour choice----> "))
            if choice == 1:
                for i in range(len(temp)):
                    normal_battlefield[temp[i][0]][temp[i][1]] = 'X'
                battlefield = normal_battlefield
            elif choice == 2:
                battlefield = hidden_battlefield
            len_1 = 1  # Bu degiskenlerin tek amaci: bir gemi batirildiginda hangi
            len_2 = 2  # gemi oldugunu gostermek icin kullandik.
            len_3 = 3  # length esit sifir olursa tum gemiler batmistir demek,
            len_4 = 4  # kazandiniz mesaji verip oyundan cikacagiz.
            while bullet > 0:
                time.sleep(1)
                print("\n")
                print('    ', end='')
                for x in range(kac_br):
                    if len(str(x)) > 1:
                        print('|', x, end='')
                    else:
                        print('| ', x, end='')
                print()
                for i in range(len(battlefield)):
                    if len(str(i)) > 1:
                        print('|', i, end='')
                    else:
                        print('| ', i, end='')
                    is_ikiBasamak = 0
                    for j in range(len(battlefield[0])):
                        if is_ikiBasamak > 9:
                            print('| ', battlefield[i][j], end='')
                        else:
                            print('| ', battlefield[i][j], end='')
                        is_ikiBasamak += 1
                    print()
                print(f"\n\n\033[36mEnter x and y position.\t\t your ammo:{bullet}\033[0m")
                is_not_posible = True
                while is_not_posible:
                    select_x = int(input('x: '))
                    select_y = int(input('y: '))
                    select_position = (select_x, select_y)
                    if select_position in trash:
                        print("\033[31mCaptan!!! we have already shot at this position, please give us a new location.\033[0m")
                        continue
                    if select_x > len(battlefield) or select_x < 0 or select_y > len(battlefield) or select_y < 0:
                        print("\033[31mOut of range!!\033[0m")
                    else:
                        is_not_posible = False
                if select_position in temp and select_position not in trash:
                    battlefield[select_x][select_y] = 'X'  # Gemi vuruldu ise 'X' basacam ve muhimati (bullet) bir azaltacam.
                    trash.append(select_position)
                    bullet -= 1
                    ind = temp.index(
                        select_position)  # randomla atadik ilk 4 konum 4luk olack sonrasi 3lu vs vs seklinde gidiyor. indislere bakip hangi gemi oldugunu bulabiliriz.
                    if ind < 4:
                        len_4 -= 1
                        if len_4 == 0:
                            print("\033[32mCaptan!!\nYou sank the ship of four units!\033[0m")
                        else:
                            print("\033[32mWell done Captan!, you hit a ship!\033[0m")
                    elif ind < 7:
                        len_3 -= 1
                        if len_3 == 0:
                            print("\033[32mCaptan!!\nYou sank the ship of three units!\033[0m")
                        else:
                            print("\033[32mWell done Captan!, you hit a ship!\033[0m")
                    elif ind < 9:
                        len_2 -= 1
                        if len_2 == 0:
                            print("\033[32mCaptan!!\nYou sank the ship of two units!\033[0m")
                        else:
                            print("\033[32mWell done Captan!, you hit a ship!\033[0m")
                    else:
                        len_1 -= 1
                        if len_1 == 0:
                            print("\033[32mCaptan!!\nYou sank the ship of one units!\033[0m")
                        else:
                            print("\033[32mWell done Captan!, you hit a ship!\033[0m")
                else:
                    battlefield[select_x][
                        select_y] = '*'  # O pozisyonda bir gemi yoksa karavana demek, onun isareti ise o yere '*' basacam ve muhimati bir azaltacam.
                    bullet -= 1
                    print("\033[31mThere is no ship in this position captain!!!\033[0m")
                length = len_1 + len_2 + len_3 + len_4
                if length == 0:
                    break
            if bullet != 0 or length == 0:
                print("\n\n\033[35mCONGRATULATIONS CAPTAN ALL OF THE ENEMY SHIP IS SUNK! ")
                print(f'and your tottal mark is {bullet}, well done captan well done!!\033[0m\n\n\n')
            elif bullet == 0:
                print("\033[31mIt's looks like bad day for you!!\033[0m\n")

            print("How about one more time?")
            choice = input('your choice(y\\n)----->').lower()
            if choice == 'yes' or choice == 'y':
                how_many_time_palayed +=1
                print('\n')
                continue
            elif choice == 'no' or choice == 'n':
                print("\tThank you so much for playing our game,\n\twe will always be here,hope to see you soon.\n\n")
                return how_many_time_palayed
            else:
                print("\n\t\033[31mWrong entry shut down the program!\033[0m")
                return how_many_time_palayed

    def word_guess():
        how_many_time_palayed = 1
        words_list = ["system", "data", "algorithm", "such", "base", "node", "model", "case",
                    "program", "information", "set", "code", "function", "process", "application", "software", "class",
                    "point", "type", "network", "tree", "object", "element", "input", "operation", "level", "memory",
                    "table", "order", "file", "variable", "language", "write", "list", "structure", "compute",
                    "sequence", "computer", "bit", "probability", "machine", "array", "page", "error", "step",
                    "search", "most", "path", "graph", "web", "length", "several", "security", "proof", "access",
                    "obtain", "matrix", "task", "image", "form", "return", "interface", "resource", "address",
                    "implementation", "loop", "first", "read", "location", "hardware", "behavior", "programming",
                    "field", "key", "parameter", "distribution", "definition", "instance", "interaction", "internet",
                    "representation", "edge", "stack", "return", "procedure", "link", "output", "block", "domain",
                    "store", "call", "device", "server", "static", "dataset", "detection", "write", "execute", "least",
                    "key"]
        # Bir kelime bilindikten sonra puanini bir sonraki kelimeye aktarabilmek icin while in disinda aldik.
        total = 0
        while True:
            extra = 0
            word = random.choice(words_list)
            length = len(word)
            clue_len = length // 3
            hiden_word = "_" * length
            vowel = 'euioa'
            cont='qwertyplkjhgfdszxcvbnm'
            correct = False
            chances = int(length ** (0.5))
            if chances < length ** (0.5):
                chances += 1
            chances_first = chances
            # Butun tahmin edilen harfleri burda tutacam terar girerse deneme hakkindan dusecem.
            trash = '' 
            trash_comma = ''
            #turkce karekter testi icin.
            turkish_char = 'üğışçö'
            # printdeki kelimeyi silmeyi unutma
            print(f"\nThis word has {length} letter.\n")
            # ipucu kadar harfi aciga kavustur.
            num = 0
            while num != clue_len:
                clue = random.randint(0, length - 1)
                for i in range(length):
                    if i == clue and hiden_word[i]=='_':
                        hiden_word = hiden_word[0:i] + word[clue] + hiden_word[i + 1:length]
                        num += 1
            print(f"Total score:{total}\tChances:{chances}\tPredicted words:{trash_comma}\t\n")
            print(*hiden_word)
            # tahmin haki bitene kadar tahmin etmesi icin.
            while chances > 0:
                guess = input("Enter a letter: ").lower()
                if guess not in vowel and guess not in cont:
                    print("\nDon't use Turrkish character!!")
                    continue        
                # tahmin edilen harfin kelimede varmi ve daha once girip girmedigini kontrol eder.
                if guess in word and guess not in trash:
                    counter = 0
                    for i in range(length):
                        if word[i] == guess and hiden_word[i]=='_':
                            hiden_word = hiden_word[0:i] + guess + hiden_word[i + 1:length]
                            counter += 1        
                    # sesli harf varsa puan karsiligi
                    if guess in vowel and counter>0:
                        total += counter * 4
                    elif guess in  cont and counter>0:
                        total += counter * 3
                    #ipculari girerse poan kesmek icin boyle bisey yaptik.
                    else:
                        chances-=1
                        total-=5
                else:
                    # yanlis tahmin yapilrsa veya trashdeki bir kelime tekrar girilirse puan dusurulur.
                    total -= 5
                    chances -= 1
                # Harfi buraya ekledik tekrar girerse tahmin hakkini azaltacagiz
                trash += guess
                trash_comma += guess + ','
                #yeni ozellik: deneme hakki bire indiginde yuzde otuzucluk bir ihtimalle istedigin yerden extra harf alabilirsin.
                if extra == 0:
                    extra = random.randrange(0, 2)
                while chances == 1 and extra == 0 and total > 0:
                    extra = 1  # whileden cikmak icin kulandik.
                    print("Boy! This day lucky day for you. I give you one more clue which position do you want me to show?")
                    print(*hiden_word)
                    slecet = int(input("Which possition do you want me to show? "))
                    if slecet < length and hiden_word[slecet - 1] == '_':
                        hiden_word = hiden_word[0:slecet - 1] + word[slecet - 1] + hiden_word[slecet:length]
                        break
                    else:
                        print("Worng entry! You lose your chance!")
                print(f"Total score:{total}\tChances:{chances}\tPredicted words:{trash_comma}\t\n")
                print(*hiden_word)
                # eger bir birine esitse kelime dogru tahmin edilmistir.
                if hiden_word == word:
                    correct = True
                    break
                # if bloguna girmiyorsa basa doner zaten tekrar else diyip continue demeye gerek yok.
            # Bir daha ayni kelimeyi sormamasi icin sorulan kelimeyi listeden kaldirdik.
            words_list.remove(word)
            # ilk tahmin hakki sondakine esitse hic hata yapilmamistir boyle olursa +5 puan verilir.
            if correct == True:
                if chances_first == chances:
                    total += 5
                print(
                    f"Well done you did it. You found my secret word! As you know, my secret word was '{word}' and your total mark is {total}.")
                print("What do you want to do now?\n\n\t1.That's easybizy fetch another word.")
                print("\t2.That's sooo boring shut down the program before I do.\n\n\n")
                choice = int(input("where go I go ------> "))
                if choice == 1:
                    how_many_time_palayed +=1
                    continue
                elif choice == 2:
                    print("\tThank you so much for playing our game,\n\twe will always be here,hope to see you soon.")
                    return how_many_time_palayed
                else:
                    print("\tWrong entry shut down the program! ")
                    return how_many_time_palayed
            else:
                print(f"Look likes it's not a good day for you. My secret word was '{word}' how about try one  more time?\n")
                print("\t1.Yeahhh! I will do this time\n\t2.That's enough for me I'm loser, I don't want play anymore.\n\n")
                choice = int(input("Where go I go ------>"))
                if choice == 1:
                    total = 0
                    how_many_time_palayed +=1
                    continue
                elif choice == 2:
                    print("\tThank you so much for playing our game,\n\twe will always be here,hope to see you soon.\n\n")
                    return how_many_time_palayed
                else:
                    print("\tWrong entry shut down the program!")
                    return how_many_time_palayed
      
    def message_u():
        control = None
        if players[which_one][12][0] != "None":    
            print(f"\n\033[32madmin:\033[0m {players[which_one][12][0]}")  
            control = True
        if control == True:
            choice = input("\033[32mDo you want to reply(yes/no)\033[0m: ").lower()
            if choice == 'yes' or choice == 'y':
                mes = input("\033[32mWhat's your message\033[0m: ")
                mes = ["None",mes] 
                return mes
            else:
                return ["None", "None"]
        else:
            choice = input("\033[32mDo you want to write a message?(yes/no)\033[0m: ").lower()
            if choice == 'yes' or choice == 'y':
                mes = input("\033[32mWhat's your message\033[0m: ")
                mes = ["None",mes] 
                return mes
            return ["None", "None"]

    while True:
        time.sleep(1) 
        print("\n\nUSER MENU")
        print("-"*34)
        print("\t\033[36m1-)  Amiral Batti      \033[0m")
        print("\t\033[36m2-)  Num Guesses       \033[0m")  
        print("\t\033[36m3-)  Word Guesses      \033[0m")  
        print("\t\033[36m4-)  Kelime Turetme    \033[0m")
        print("\t\033[36m5-)  Tas-Kagit-Makas   \033[0m")  
        print("\t\033[36m6-)  Tombala Oyunu     \033[0m")  
        print("\t\033[36m7-)  Message Box       \033[0m") 
        print("\t\033[36m8-)  Exit that Program \033[0m") 
        choice = input("\n\nYour chice(1-8) ----> ") 
        if choice == '1':
            amiral = amiral_batti()
            players[which_one][6] = str(int(players[which_one][8]) + amiral)
        elif choice == '2':
            sayi = num_guess() 
            players[which_one][7] = int(players[which_one][7]) + sayi      
        elif choice == '3':
            kelime = word_guess() 
            players[which_one][8] = int(players[which_one][8]) + kelime       
        elif choice == '4':
            print("\033[36mCOMIG SOON\033[0m")       
        elif choice == '5':
            print("\033[36mCOMING SOON\033[0m")        
        elif choice == '6':
            print("\033[36mCOMING SOON\033[0m") 
        elif choice == '7':
            mes = message_u()
            players[which_one][12] = mes       
        elif choice == '8':
            print("Logging out...") 
            after = int(time.time())
            time_time = (after - before) //60
            players[which_one][5] =  int(players[which_one][5]) + time_time
            file = open("22100011011.csv","w")
            first_line = (",".join(first_line))+'\n'
            file.write(first_line)
            for player in players:
                mess = ("|".join(player[12]))
                file.write(f"{player[0]},{player[1]},{player[2]},{player[3]},{player[4]},{player[5]},{player[6]},{player[7]},{player[8]},{player[9]},{player[10]},{player[11]},{mess}\n") 
            break
        else:
            print("\n\n\033[1;33;41m", " "*32, "\n", " "*10, "Wrong entry!!", " "*10, "\n", " "*32, "\033[0m\n\n") 

#hangi menu gelecek, eger oyuncu menusu gelecekse hangi oyuncu giris yaptigi "which_one" value'su ile tuttuk.
which_one = login()
if which_one == -1 :
    admin_menu()
else:
    user_menu(which_one)