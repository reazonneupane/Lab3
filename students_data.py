def student_profile(**kwargs):
    for key, value in kwargs.items():
        print(f"{key.capitalize()}: {value}")


student_profile(name="Reazon", age=21, grade="A+")