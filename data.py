def get_Movies():
    movies = ["Titanic", "Avatar", "Barbie", "Frozen", "The Lion King"]
    return movies

def add_Movies():
    newMovieList = get_Movies()
    newMovieList.append("Spider-Man")
    newMovieList.append("Joker")

    return newMovieList

def get_games():
    games = ["Minecraft", "Fortnite", "Roblox", "Fifa", "GTA"]
    return games

def get_shopping_list():
    shopping = ["Milk", "Bread", "Egg"]
    shopping.append("Cheese")
    shopping.insert(1, "Äpple")
    return shopping

def remove_shopping_items():
    shopping = ["Milk", "Bread", "Egg", "Cheese"]
    shopping.remove("Bread")
    remove_item = shopping.pop(1)
    return shopping

def get_numbers():
    return [20, 12, 84, 2]
    
import random
from unicodedata import name

def create_data(amount):
    listOfData = []

    for i in range(amount):
        number = random.randint(1, 50)
        listOfData.append(number)

    return listOfData

def datalista ():
    data = [10, 10, 20, 30, 30, 30, 40]
    return data


def fruktlista (name):
    frukt = ["Äpple, Apelsin, Kiwi"]
    
    for i in(name):
        number = random.randint(1, 10)
        frukt.append(number)

    return frukt
