
student={
    "name":"kumkum",
    "roll":"29",
    "age":"21",
    "grade":"A",
    "city":"purnia"

}
student1={
    "john":{
    "first":"john",
    "last":"doe",
    "age":"20",
    "grade":"A",
    "city":"purnia",
    "address":{
        "street":"128 main st",
        "city":"purnia",
        "state":"bihar",
        "zip":"12345"
       },
    "courses":["math","science","history"]
  },
  "jane":{
    "first":"jane",
    "last":"smith",
    "roll":"33",
    "age":"24",
    "address":{
        "street":"flm 123 st",
         "city":"othertown",
         "state":"ny",
         "zip":"67890"
        },
    "courses":["english","art","music"]

  }
}
print(student1["jane"]["address"]["zip"])
print("=====================")

print(student)
#accessing the elements by key
print("name:",student["name"])
print("age:",student["age"])
print("grade:",student["grade"])
print("city:",student["city"])

#add a new element in the dictionary
student["state"]="Bihar"
student["roll no"]=10
print(student)

#remove a element from dictionary
del student["roll no"]
print(student)

#remove item using pop
student.pop("grade")
print(student)
