print ("======================================================")
print ("                       MI CALCULADORA                 ")
print ("======================================================")

while True:
    print ("")
    print ("¿Que operacion deseas realizar")
    print ("1.Sumar")
    print ("2.Restar")
    print ("3.Multiplicacion")
    print ("4.division")
    print ("5.potenciacion") 
    print ("6.radicacion")    
    print ("7. salir")
    print ("----------------")
    opcion = input ("Elige una opcion:")
    if opcion == "1":
        num1 = input ("Ingresa el primer numero:")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo:")
        num2 =  int (num2)
        print ("El resultado de la suma es:",num1+num2)
      
    if opcion == "2":
       num1 = input ("Ingresa el primer numero:")
       num1 = int (num1)
       num2 = input ("Ingresa el segundo numero:")
       num2 = int (num2)
       print ("El resultado de la resta es:",num1-num2)
          
    if opcion == "3":
        num1 = input ("Ingresa el primer numero:")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo:")
        num2 = int (num2)
        print ("El resultado de la multiplicacion es:",num1*num2)

    if opcion == "4":
        num1 = input ("Ingresa el primer numero:")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero:")
        num2 = int (num2)
        print ("El resultado de la division:",num1/num2)

    if opcion == "5":
        num1 = input ("Ingresa el primer numero:")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero:")
        num2 = int (num2)
        print ("El resultado de la potenciacion:",num1**num2)

    if opcion == "6":
        num1 = input ("Ingresa el primer numero:")
        num1 = int (num1)
        num2 = input ("Ingresa el segundo numero:")
        num2 = int (num2)
        print ("El resultado de la radicacion:",num1**(1/num2) )

    if opcion == "7":
        print ("¡Gracias por usar mi calculadora!")
        break
    else:
        print ("Opcion incorrecta. Intenta nuevamente.")

        print ("------------------------")
        print ("    ¡HASTA PRONTO!")
        print ("---------------------------")