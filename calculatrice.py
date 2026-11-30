def reconnaitre_operateur (expression , debut) :
    if  expression[debut] in ('+' , '-' , '*' , '/') :
        return (expression[debut] , debut+1 , True) 
    else :
        return ('', debut, False)
         



def reconnaitre_parenthse_ouvrante (expression , debut) :
    if  debut < len(expression) and expression[debut] == '(' :
        return (debut + 1 , True) 
    else :
        return (debut , False )  



def reconnaitre_parenthse_fermante (expression , debut) : 
    if  debut < len(expression) and expression[debut] == ')' :
        return (debut+1 , True) 
    else :
        return (debut , False) 






def reconnaitre_nombre (expression , debut):
    i = debut 
    nombre = ""
    chiff_lu = False

    if debut >= len(expression) or not expression[debut].isdigit():
        return  (0.0, debut, False)
    while i < len(expression) : 
        if expression[i].isdigit() :
            nombre = nombre + expression[i]
            chiff_lu = True
            i = i+1

        elif expression[i] in ('.' , ',') :
            if '.' in nombre or ',' in nombre :
                return (0.0, debut, False)
            
            nombre = nombre + expression[i]
            i = i + 1 

        else :
             break  
        
    if chiff_lu == True :
        nombre = nombre.replace(',', '.')
        return  (float(nombre), i, True)   
    else :
        return  (0 , 0 , False)
           
    





def reconnaitre_operande(expression , debut):
    if  debut >= len(expression) :
        return (0.0 , debut , False , False)
    
    if  expression[debut].isdigit():
        valeur, prochain_indice , syntaxe_ok = reconnaitre_nombre (expression , debut)
        if  syntaxe_ok :
            return (valeur , prochain_indice , True , True)
        else :
             return (0.0 , debut , False , False)
        
    elif expression[debut] == '(':
        return calculer_operation(expression, debut)
    else :
        return (0.0 , debut , False , False)

       


def calculer_operation(expression , debut) :
    prochain_indice , syntaxe_ok = reconnaitre_parenthse_ouvrante (expression , debut)
    if not syntaxe_ok :
        return (0.0, debut, False, False)
    debut = prochain_indice


    operande1 , prochain_indice , syntaxe_ok , semantique_ok = reconnaitre_operande (expression , debut)
    if not syntaxe_ok or not semantique_ok:
        return (0.0, prochain_indice , syntaxe_ok, semantique_ok)
    debut = prochain_indice 


    operateur, prochain_indice , syntaxe_ok = reconnaitre_operateur (expression , debut)
    if not syntaxe_ok :
        return (0.0, debut, False, False)
    debut = prochain_indice 


    operande2, prochain_indice , syntaxe_ok , semantique_ok = reconnaitre_operande (expression , debut)
    if not syntaxe_ok or not semantique_ok:
        return (0.0, prochain_indice , syntaxe_ok, semantique_ok )
    debut = prochain_indice 


    prochain_indice , syntaxe_ok = reconnaitre_parenthse_fermante (expression , debut)
    if not syntaxe_ok :
        return (0.0, debut, False, False)
    


    if operateur == '+' :
        resultat = operande1 + operande2 
    elif  operateur == '-' :
        resultat = operande1 - operande2 
    elif  operateur == '*' :
        resultat = operande1 * operande2 
    elif  operateur == '/' :
        if operande2 == 0 :
            return  (0.0, prochain_indice, True, False) 
        else :
            resultat = operande1 / operande2 
    
    return  (resultat, prochain_indice, True, True)






def calculer(expression):
  
  resultat, prochain_indice, syntaxe_ok , semantique_ok = calculer_operation(expression , 0)
  if not syntaxe_ok :
      return (0.0 , False , False)
  if prochain_indice != len(expression):
        return (0.0, False, False)
  if not semantique_ok :
      return (0.0 , True , False)
  else :
      return (resultat , True , True)
  

  
   

   


expression = input("Entrez une expression mathematique : ")

valeur, syntaxe_ok, semantique_ok = calculer(expression)

if not syntaxe_ok:
    print("Erreur de syntaxe")
elif not semantique_ok:
    print("Erreur de sémantique")
else:
    print(valeur)


            
            






























