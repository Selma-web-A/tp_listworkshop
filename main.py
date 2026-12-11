import data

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
    