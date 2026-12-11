import data
<<<<<<< HEAD
movies = data.get_Movies()
print(movies)
print(len(movies))

newMovies = data.add_Movies()

print(newMovies)
print(len(newMovies))

print(movies[0])
print(movies[2])
print(movies[-1])

movies[1] = "Joker"

print(movies)

games = data.get_games()
print(games)
print(len(games))


shopping = data.get_shopping_list()
print(shopping)
print(len(shopping))


shopping = data.remove_shopping_items()
print("Kvar i listan:", shopping)
print("Antal varor:", len(shopping))

numbers = data.get_numbers()
print("Alla siffror:")
for number in numbers:
    print(number)
print("Siffror gånger 2:")
for number in numbers:
    print(number * 2)
    
=======
import diagram

buu = 50

my_data = data.create_data(buu)

print(my_data)


my_datalista = data.datalista ()
print(my_datalista)

number = (1, 10)
my_fruktlista = data.fruktlista (number)
print(my_fruktlista)
diagram.show_histogram(my_fruktlista)
>>>>>>> a4161d68c7ee919b0c02f65dfd5ec6d37fc1a77c
