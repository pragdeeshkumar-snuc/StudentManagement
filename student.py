d={101: {"name": "Arun", "age": 17, "gender": "M"}}

def add_student():
	user_in = input("Enter id name age gender: ")
	inp = user_in.split()
	
	d[int(inp[0])] = {"name": inp[1], "age": int(inp[2]), "gender": inp[3]}
	print(d)
	
	validate_student(inp[1], int(inp[2]), inp[3])
	
def display_students():
	for k,v in d.items():
		print(f"Id: {k}")
		for k1,v1 in v.items():
			print(f"{k1}: {v1}")
		print("\n")
			
def search_student():
	user_in1= int(input("Enter the students id: "))
	
	stud = d.get(user_in1, "Student Not found")
	
	if stud != "Student Not found":
		print(f"Student's id: {user_in1}")
		for k,v in stud.items():
			print(f"{k}: {v}")
		print("\n")
	else:
		print(stud)
		
def delete_student():
	user_in1= int(input("Enter the students id: "))
	
	stud = d.pop(user_in1, "Student Not found")
	
	if stud == "Student Not found":
		print(stud)
	else:
		print("Successfully removed the student with id:", user_in1)
		
def update_student():
    user_in1 = int(input("Enter the students id: "))

    stud = d.get(user_in1, "Student Not found")

    if stud != "Student Not found":
        user_in2 = input("Enter name age gender: ")
        inp = user_in2.split()

        d[user_in1] = {
            "name": inp[0],
            "age": int(inp[1]),
            "gender": inp[2]
        }
        print("Successfully updated")
    else:
        print(stud)

def validate_student(name, age, gender):
	is_valid = True
	if name=="":
		print("Invalid student name")
		return False
		is_valid = False
	if (age < 17 or age > 30):
		print("Invalid age")
		return False
		is_valid = False
	if gender=="":
		print("Invalid gender")
		return False
		is_valid = False
		
	if is_valid:
		print("Student details are valid")
		return True
	

