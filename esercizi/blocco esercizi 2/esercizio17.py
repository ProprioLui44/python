def person(**p):
    print("name: ", p[name])
    print("surname: " + p[surname])
    for name, surname in p.items:
        print(name, surname)

person(name = "po", surname = "panda")