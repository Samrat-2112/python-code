# KBC Model 
questions = [
    ['Q1) What is mass of a substance per unit volume','Surface Tension','Weight','Density','Viscosity','c'],
    ['Q2) Length of Gunters chain','33 feet','66 feet','100 feet','150 feet','b'],
    ['Q3) What is the SI unit of electric resistance','Ohm','Volt','Ampere','Farad','a'],
    ['Q4) Which instrument is used to measure atmospheric pressure','Hygrometer','Anemometer','Barometer','Manometer','c'],
    ['Q5) How many links are there in an Engineer chain','50','66','100','150','c'],
    ['Q6) What is the chemical symbol for gold','Ag','Au','Fe','Pb','b'],
    ['Q7) Which law states that current is directly proportional to voltage at constant temperature','Faraday Law','Hooke Law','Ohm Law','Boyle Law','c'],
    ['Q8) What is the freezing point of pure water at standard atmospheric pressure','0 C','32 C','100 C','-273 C','a'],
    ['Q9) Which planet in our solar system has the most moons','Mars','Venus','Saturn','Mercury','c'],
    ['Q10) What is the unit of dynamic viscosity in SI units','Pascal-second','Newton-meter','Joule-second','Watt-second','a'],
    ['Q11) Who invented the mercury barometer','Evangelista Torricelli','Galileo Galilei','Blaise Pascal','Isaac Newton','a'],
    ['Q12) What is the specific gravity of water at 4 C','0.5','1.0','9.81','13.6','b'],
    ['Q13) Which gas makes up the largest percentage of Earth atmosphere','Oxygen','Carbon Dioxide','Argon','Nitrogen','d'],
    ['Q14) What is the angle of repose primarily dependent on','Volume of soil','Friction between particles','Color of soil','Atmospheric pressure','b'],
    ['Q15) Which metal is liquid at standard room temperature','Gallium','Mercury','Sodium','Zinc','b'],
    ['Q16) What is the power of a lens with a focal length of 50 cm','+0.5 D','+2.0 D','-2.0 D','+5.0 D','b'],
]

levels = [5000,10000,15000,20000,25000,50000,100000,200000,300000,500000,750000,1250000,2500000,5000000,10000000,70000000]

money = 0
safe_money = 0

for i in range(0,len(questions)):

    question = questions[i]
    correct_ans = question[5]

    print(f'\nQuestion for Rs.{levels[i]}')
    print(f'{question[0]}')

    print(f'a.{question[1]}            b.{question[2]}         c.{question[3]}            d.{question[4]}')

    ans = input('Enter your choice (a/b/c/d) or q to quit: ').strip().lower()

    if ans == 'q':
     print(f'Well played!! , you chose to quit. You take home Rs.{money}')
     break

    if ans not in ['a','b','c','d']:
     print('Enter a valid option!!')
     continue
    
    if ans == correct_ans:
     money = levels[i]
     print(f'You are correct!!.You have won Rs.{money}')

     if i == 4 or i == 11:
        safe_money = money

    else:
      print(f'You have given wrong answer!!.The correct answer was {correct_ans}')
      money = safe_money
      print(f'You have won Rs.{money}')
      break