Diversity = 5
Productivity = 5
Libertarianism_Score = 5
Meritocracy_Score = 5
RawlsianEgalitarianism_Score = 5

def Start():
    global Diversity
    global Productivity
    global Libertarianism_Score
    global Meritocracy_Score
    global RawlsianEgalitarianism_Score

    Diversity = 5
    Productivity = 5
    Libertarianism_Score = 5
    Meritocracy_Score = 5
    RawlsianEgalitarianism_Score = 5

    print ("===C.A.F.E Simulator===")

    print("""Welcome to C.A.F.E Simulator!
You are a new manager in the Corporation Association Firm Enterprise Limited, a finance company, and you have the responsibility to hire new employees and navigate different options for the company.

However, your superiors have asked you to focus on the justice of the company and to focus on a specific theory of distributive justice. They give you a day to make decisions in order to prove that you can execute this.

What theory are you going to follow?""")

    FirstChoice = input("Type 1 for Libertarianism or 2 for Meritocracy or 3 for Rawlsian Egalitarianism") 

    if FirstChoice == "1":
        Libertarian_Path()

    elif FirstChoice == "2":
        Meritocracy_Path ()

    elif FirstChoice == "3":
        RawlsianEgalitarianism_Path ()

    else:
        print ("Invalid Choice")
        Start()
    

def Libertarian_Path():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Welcome Libertarianist! Now you’re in charge of the C.A.F.E, there are a few things you need to consider. 

First, the diversity of your team.

Diversity: {Diversity}

This will show you how much of your team is the same. While diversity is not vital, you should pay attention to how your choices and your theory of justice affects it. 
Secondly, your productivity.

Productivity: {Productivity}

You must pay attention to this, as if it reaches 0, you will be fired. What use is a manager that creates a unproductive team?

Finally, the most important score of all: Your Libertarianism score.

Theory Score: {Libertarianism_Score}

Your goal is to make your Libertarianism score as high as possible, as that demonstrates that you are following Libertarianism and will make the company happy.

If your score reaches 0, you will be FIRED, as your whole purpose at this company is to align it with Libertarianist values.""")

    Continue = input("Type 'Ready' to continue")

    if Continue.lower() == "ready":
        FirstLibertarianScenario()

    else:
        print ("There's no other option...")
        FirstLibertarianScenario()

def FirstLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

The company hosts a dinner to celebrate your new position, and a man approaches you. It’s Beff Jezos, and he just offered you $2 million to employ his son, Tonald Drump!

Sure, Tonald dropped out of college, has never had a job, and apparently just wants somewhere to crash during the day, but for $2 million?

Do you accept?""")

    TonaldHire = input ("Type 'Yes' to accept, type 'No' to turn down the offer.")

    if TonaldHire.lower() == "yes":
        Diversity -= 1
        Productivity -= 1
        Libertarianism_Score += 1
        SecondLibertarianScenario()

    elif TonaldHire.lower() == "no":
        Productivity += 1
        SecondLibertarianScenario()

    else:
        print ("Invalid Choice")
        FirstLibertarianScenario()

def SecondLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

On your first day, Barren Wuffet walks into your office, asking for a job. He is highly qualified and has lots of experience in your field.

However, he asks for a salary higher than you would normally offer.

Despite this, do you still accept his application?""")

    WuffetHire = input ("Type 'Yes' to accept, type 'No' to turn down the application")

    if WuffetHire.lower() == "yes":
        Diversity -= 1
        Productivity += 1
        Libertarianism_Score += 1
        ThirdLibertarianScenario()

    elif WuffetHire.lower() == "no":
        Productivity -= 1
        ThirdLibertarianScenario()

    else:
        print ("Invalid Choice")
        SecondLibertarianScenario()

def ThirdLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

Your secretary, Bam Peasly, comes running into your office - Apparently a employee was caught making extremely racist comments to one of your coloured employees!

She asks you if you will intervene and fire the racist employee.

What is your answer?""")

    RacistIntervention = input ("Type 'Yes' to intervene, type 'No' to leave them to resolve it independently")

    if RacistIntervention.lower() == "yes":
        Diversity += 1
        Productivity += 1
        Libertarianism_Score -= 1
        FourthLibertarianScenario()

    elif RacistIntervention.lower() == "no":
        Diversity -= 1
        Libertarianism_Score += 1
        FourthLibertarianScenario()

    else:
        print ("Invalid Choice")
        ThirdLibertarianScenario()

def FourthLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

As you return to your desk, you find a new job application.

A man named Rave Damsey, who has no formal training or degree of any sort is asking for a job.

However, he has built his own financial literacy site and has lots of other experience.

Do you hire him?""")

    DamseyHire = input ("Type 'Yes' to accept, type 'No' to turn down the application")

    if DamseyHire.lower() == "yes":
        Diversity += 1
        Productivity += 1
        Libertarianism_Score += 1
        FifthLibertarianScenario()

    elif DamseyHire.lower() == "no":
        Diversity -= 1
        Productivity -= 1
        Libertarianism_Score += 1
        FifthLibertarianScenario()

    else:
        print ("Invalid Choice")
        FourthLibertarianScenario()

def FifthLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

While you are on your lunch break, a pregant woman approaches you.

She introduces herself as Shonna Deridan and says she is here to ask for an extended maternity leave beyond that which is in her contract as there have been complications with her pregnancy.

Do you grant her longer maternity leave?""")

    MaternityLeave = input ("Type 'Yes' to grant, type 'No' to turn her down")

    if MaternityLeave.lower() == "yes":
        Diversity += 1
        Productivity -= 1
        Libertarianism_Score -= 1
        SixthLibertarianScenario()

    elif MaternityLeave.lower() == "no":
        Productivity += 1
        Libertarianism_Score += 1
        SixthLibertarianScenario()

    else:
        print ("Invalid Choice")
        FifthLibertarianScenario()

def SixthLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

As you return to your office, your secretary approaches you again.

She tells you that one employee has been stealing credit for anothers work.

She gives you the option to punish the thief accordingly, or leave them to settle it independently.

How do you respond?""")

    ThiefPunishment = input ("Type 'Yes' to punish the their, type 'No' to leave it alone")

    if ThiefPunishment.lower() == "yes":
        Productivity += 1
        Libertarianism_Score += 1
        SeventhLibertarianScenario()

    elif ThiefPunishment.lower() == "no":
        Libertarianism_Score -= 1
        SeventhLibertarianScenario()

    else:
        print ("Invalid Choice")
        SixthLibertarianScenario()

def SeventhLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

Once you finally get back to your desk, you learn that your company has partnered with a charity in Cambodia in an effort to better public perception.

Your CEO has asked you if they can take a set percentage of each of your employees wages (a tax) to then send to the charity.

This money would be used to provide shelter and food to single mothers and no doubt better many lives.

What would you like to do?""")

    CambodiaCharity = input ("Type 'Yes' to tax your employees, type 'No' to refuse the tax")

    if CambodiaCharity.lower() == "yes":
        Productivity -= 1
        Libertarianism_Score -= 1
        EighthLibertarianScenario()

    elif CambodiaCharity.lower() == "no":
        Libertarianism_Score += 1
        EighthLibertarianScenario()

    else:
        print ("Invalid Choice")
        SeventhLibertarianScenario()

def EighthLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

When you get around to checking your application page, you find someone who is qualified and capable for the job has applied.

However, their application states that they require the company to be responsible for their equipment, as they cannot afford it themselves.

Do you accept their application?""")

    EquipmentSupport = input ("Type 'Yes' to accept, type 'No' to turn down")

    if EquipmentSupport.lower() == "yes":
        Diversity += 1 
        Productivity -= 1
        Libertarianism_Score -= 1
        NinthLibertarianScenario()

    elif EquipmentSupport.lower() == "no": 
        Productivity += 1
        Libertarianism_Score += 1
        NinthLibertarianScenario()

    else:
        print ("Invalid Choice")
        EighthLibertarianScenario()

def NinthLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

As you work, you receive an email from a higher-up of the company.

They are suggesting that you offer employees a bonus for a 45 hour work week as a way to encourage them to work more.

Do you implement this bonus policy?""")

    BonusPolicy = input ("Type 'Yes' to implement policy, type 'No' to discard policy")

    if BonusPolicy.lower() == "yes": 
        Productivity += 1
        Libertarianism_Score += 1
        TenthLibertarianScenario()

    elif BonusPolicy.lower() == "no": 
        Productivity -= 1
        Libertarianism_Score -= 1
        TenthLibertarianScenario()

    else:
        print ("Invalid Choice")
        NinthLibertarianScenario()

def TenthLibertarianScenario ():
    global Diversity
    global Productivity
    global Libertarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

Just as you are packing up to leave after your trial day, you notice a final email.

It is from a talented, high performing intern who, despite their experience, does not have the university qualification necessary for a place at the company.

They are asking that you fund their qualification to allow them to then work for the company.

Do you accept this request?""")

    EducationFund = input ("Type 'Yes' to accept, type 'No' to ignore")

    if EducationFund.lower() == "yes": 
        Productivity -= 1
        Libertarianism_Score -= 1
        Diversity += 1
        LibertarianEnding()

    elif EducationFund.lower() == "no": 
        Productivity -= 1
        Libertarianism_Score -= 1
        LibertarianEnding()

    else:
        print ("Invalid Choice")
        TenthLibertarianScenario()

def LibertarianEnding ():

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Libertarianism_Score}

Congratulations! You succesfully finished your trial day!""")

    if Libertarianism_Score >= 8:
        print ("You managed to follow Libertarianism principles in a way that was not detrimental for the company!")

    else:
        print ("You didn't exactly follow Libertarian principles, but at least you didn't damage the company!")

    if Diversity >= 7:
        print ("Your offices are whirlwinds of colours and different opinions, allowing for more creative and ingenious teams!")

    else:
        print ("Most of your employees are white guys named Joe, but at least they get the job done!")

    if Productivity >= 7:
        print ("Your teams are incredibily effecient and get jobs done much faster than average!")

    else:
        print ("Although your teams are a bit slow, they do eventually produce results, which is better than nothing!")

    Restart = input("Would you like to play again? Type 'Yes' to restart game")

    if Restart.lower() == "yes":
        Start ()

    else:
        print ("Thank you for playing!")

def Meritocracy_Path():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Welcome Meritocrat! Now you’re in charge of the C.A.F.E, there are a few things you need to consider. 

First, the diversity of your team.

Diversity: {Diversity}

This will show you how much of your team is the same. While diversity is not vital, you should pay attention to how your choices and your theory of justice affects it. 
Secondly, your productivity.

Productivity: {Productivity}

You must pay attention to this, as if it reaches 0, you will be fired. What use is a manager that creates a unproductive team?

Finally, the most important score of all: Your Meritocracy score.

Theory Score: {Meritocracy_Score}

Your goal is to make your Meritocracy score as high as possible, as that demonstrates that you are following Meritocracy and will make the company happy.

If your score reaches 0, you will be FIRED, as your whole purpose at this company is to align it with Meritocratic values.""")

    Continue = input("Type 'Ready' to continue")

    if Continue.lower() == "ready":
        FirstMeritocraticScenario()

    else:
        print ("There's no other option...")
        FirstMeritocraticScenario()

def FirstMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

The company hosts a dinner to celebrate your new position, and a man approaches you. It’s Beff Jezos, and he just offered you $2 million to employ his son, Tonald Drump!

Sure, Tonald dropped out of college, has never had a job, and apparently just wants somewhere to crash during the day, but for $2 million?

Do you accept?""")

    TonaldHire = input ("Type 'Yes' to accept, type 'No' to turn down the offer.")

    if TonaldHire.lower() == "yes":
        Diversity -= 1
        Productivity -= 1
        Meritocracy_Score -= 1
        SecondMeritocraticScenario()

    elif TonaldHire.lower() == "no":
        Productivity += 1
        Meritocracy_Score += 1
        SecondMeritocraticScenario()

    else:
        print ("Invalid Choice")
        FirstMeritocraticScenario()

def SecondMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

As you walk in the door at the start of the day, two people approach you. They explain they are competing for a promotion.

One has been devoted to the company for 20 years and has produced steady results.

The other is a newcomer who has so far produced higher quality results.

Which do you chose to promote?""")

    CompetedPromotion = input ("Type 'newcomer' to promote the newcomer, type 'old-timer' to promote the long-term employee.")

    if CompetedPromotion.lower() == "newcomer":
        Diversity += 1
        Productivity -= 1
        Meritocracy_Score += 1
        ThirdMeritocraticScenario()

    elif CompetedPromotion.lower() == "old-timer":
        Diversity -= 1
        Productivity += 1
        Meritocracy_Score -= 1
        ThirdMeritocraticScenario()

    else:
        print ("Invalid Choice")
        SecondMeritocraticScenario()

def ThirdMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

Once you get to your office, you open your email to find an offer from a skills training company.

They are offering you a male-only training session for your entire team at a discounted price.

Do you accept the offer?""")

    MaleTraining = input ("Type 'Yes' to accept the offer, type 'No' to reject it")

    if MaleTraining.lower() == "yes":
        Diversity -= 1
        Productivity += 1
        Meritocracy_Score += 1
        FourthMeritocraticScenario()

    elif MaleTraining.lower() == "no":
        Diversity += 1
        Productivity -= 1
        Meritocracy_Score -= 1
        FourthMeritocraticScenario()

    else:
        print ("Invalid Choice")
        ThirdMeritocraticScenario()

def FourthMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

As you open the job application site, you find a man named Dave Ramsey, who has no formal training or degree of any sort, is asking for a job.

However, he has built his own financial literacy site and has lots of other experience.

Do you hire him?""")

    RamseyHire = input ("Type 'Yes' to hire, type 'No' to reject")

    if RamseyHire.lower() == "yes":
        Diversity += 1
        Productivity += 1
        Meritocracy_Score += 1
        FifthMeritocraticScenario()

    elif RamseyHire.lower() == "no":
        Diversity -= 1
        Productivity -= 1
        Meritocracy_Score -= 1
        FifthMeritocraticScenario()

    else:
        print ("Invalid Choice")
        FourthMeritocraticScenario()

def FifthMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

While you are on your lunch break, a pregant woman approaches you.

She introduces herself as Shonna Deridan and says she is here to ask for an extended maternity leave beyond that which is in her contract as there have been complications with her pregnancy.

Do you grant her longer maternity leave?""")

    MaternityLeave = input ("Type 'Yes' to grant, type 'No' to reject")

    if MaternityLeave.lower() == "yes":
        Diversity += 1
        Productivity -= 1
        Meritocracy_Score -= 1
        SixthMeritocraticScenario()

    elif MaternityLeave.lower() == "no":
        Diversity -= 1
        Productivity += 1
        Meritocracy_Score += 1
        SixthMeritocraticScenario()

    else:
        print ("Invalid Choice")
        FifthMeritocraticScenario()

def SixthMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

When you return to your desk, you find a new application.

A coloured person who started out incredibly poor managed to work their way up to nearly the level that you are currently hiring.

Do you hire them despite their difference in skill in the hope that they continue to improve?""")

    ColouredHire = input ("Type 'Yes' to hire, type 'No' to reject")

    if ColouredHire.lower() == "yes":
        Diversity += 1
        Productivity -= 1
        Meritocracy_Score -= 1
        SeventhMeritocraticScenario()

    elif ColouredHire.lower() == "no":
        Diversity -= 1
        Productivity += 1
        Meritocracy_Score += 1
        SeventhMeritocraticScenario()

    else:
        print ("Invalid Choice")
        SixthMeritocraticScenario()

def SeventhMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

When checking your email, you find an offer from an elite university asking with a offer.

They suggest that in return for them recommending C.A.F.E to their graduates as a workplace, the graduates get priority when hiring.

Do you accept the offer?""")

    EliteGraduates = input ("Type 'Yes' to accept, type 'No' to reject")

    if EliteGraduates.lower() == "yes":
        Diversity -= 1
        Productivity += 1
        Meritocracy_Score += 1
        EighthMeritocraticScenario()

    elif EliteGraduates.lower() == "no":
        Diversity += 1
        Productivity -= 1
        Meritocracy_Score -= 1
        EighthMeritocraticScenario()

    else:
        print ("Invalid Choice")
        SeventhMeritocraticScenario()

def EighthMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

You notice a new job application from a man called Epffrey Jepstein, a known pedophile.

He is incredibily qualified and experienced in the field, and would like a job at your company.

Do you accept his application?""")

    EpffreyHire = input ("Type 'Yes' to accept, type 'No' to reject")

    if EpffreyHire.lower() == "yes":
        Diversity -= 1
        Productivity += 1
        Meritocracy_Score += 1
        NinthMeritocraticScenario()

    elif EpffreyHire.lower() == "no":
        Diversity += 1
        Productivity -= 1
        Meritocracy_Score -= 1
        NinthMeritocraticScenario()

    else:
        print ("Invalid Choice")
        EighthMeritocraticScenario()

def NinthMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

As you begin to leave the office, your secretary enters with a suggestion from your superiors.

They suggest that you could give your team raises based on their economic class, with lower classes getting a higher raise.

Do you implement this policy?""")

    ClassRaise = input ("Type 'Yes' to implement, type 'No' to reject")

    if ClassRaise.lower() == "yes":
        Diversity += 1
        Meritocracy_Score -= 1
        TenthMeritocraticScenario()

    elif ClassRaise.lower() == "no":
        Diversity -= 1
        Meritocracy_Score += 1
        TenthMeritocraticScenario()

    else:
        print ("Invalid Choice")
        NinthMeritocraticScenario()

def TenthMeritocraticScenario ():
    global Diversity
    global Productivity
    global Meritocracy_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

Just as you are leaving the company building for the day, a disabled person approaches you.

They tell you how they wish to work for the company, however due to their disability they cannot work at the office building.

This will cause them to produce inferior results due to lacking equipment at home.

Do you accept their application?""")

    DisabledHire = input ("Type 'Yes' to accept, type 'No' to reject")

    if DisabledHire.lower() == "yes":
        Diversity += 1
        Productivity -=1
        Meritocracy_Score -= 1
        MeritocracyEnding()

    elif DisabledHire.lower() == "no":
        Diversity -= 1
        Productivity +=1
        Meritocracy_Score += 1
        MeritocracyEnding()

    else:
        print ("Invalid Choice")
        TenthMeritocraticScenario()

def MeritocracyEnding ():

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {Meritocracy_Score}

Congratulations! You succesfully finished your trial day!""")

    if Meritocracy_Score >= 8:
        print ("You managed to follow Meritocracy principles in a way that was not detrimental for the company!")

    else:
        print ("You didn't exactly follow Meritocracy principles, but at least you didn't damage the company!")

    if Diversity >= 7:
        print ("Your offices are whirlwinds of colours and different opinions, allowing for more creative and ingenious teams!")

    else:
        print ("Most of your employees are white guys named Joe, but at least they get the job done!")

    if Productivity >= 7:
        print ("Your teams are incredibily effecient and get jobs done much faster than average!")

    else:
        print ("Although your teams are a bit slow, they do eventually produce results, which is better than nothing!")

    Restart = input("Would you like to play again? Type 'Yes' to restart game")

    if Restart.lower() == "yes":
        Start ()

    else:
        print ("Thank you for playing!")

def RawlsianEgalitarianism_Path():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Welcome Rawlsian Egalitarianist! Now you’re in charge of the C.A.F.E, there are a few things you need to consider. 

First, the diversity of your team.

Diversity: {Diversity}

This will show you how much of your team is the same. While diversity is not vital, you should pay attention to how your choices and your theory of justice affects it. 
Secondly, your productivity.

Productivity: {Productivity}

You must pay attention to this, as if it reaches 0, you will be fired. What use is a manager that creates a unproductive team?

Finally, the most important score of all: Your Rawlsian Egalitarian score.

Theory Score: {RawlsianEgalitarianism_Score}

Your goal is to make your Rawlsian Egalitarian score as high as possible, as that demonstrates that you are following Rawlsian Egalitarianism and will make the company happy.

If your score reaches 0, you will be FIRED, as your whole purpose at this company is to align it with Libertarianist values.""")

    Continue = input("Type 'Ready' to continue")

    if Continue.lower() == "ready":
        FirstRawlsianScenario()

    else:
        print ("There's no other option...")
        FirstRawlsianScenario()

def FirstRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

The company hosts a dinner to celebrate your new position, and a man approaches you. It’s Beff Jezos, and he just offered you $2 million to employ his son, Tonald Drump!

Sure, Tonald dropped out of college, has never had a job, and apparently just wants somewhere to crash during the day, but for $2 million?

Do you accept?""")

    TonaldHire = input ("Type 'Yes' to accept, type 'No' to turn down the offer.")

    if TonaldHire.lower() == "yes":
        Diversity -= 1
        Productivity -= 1
        RawlsianEgalitarianism_Score -= 1
        SecondRawlsianScenario()

    elif TonaldHire.lower() == "no":
        Productivity += 1
        RawlsianEgalitarianism_Score +=1
        SecondRawlsianScenario()

    else:
        print ("Invalid Choice")
        FirstRawlsianScenario()

def SecondRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

While you are in the lift heading up to your office, a pregant woman approaches you.

She introduces herself as Shonna Deridan and says she is here to ask for an extended maternity leave beyond that which is in her contract as there have been complications with her pregnancy.

Do you grant her longer maternity leave?""")

    MaternityLeave = input ("Type 'Yes' to grant, type 'No' to reject")

    if MaternityLeave.lower() == "yes":
        Diversity += 1
        Productivity -= 1
        RawlsianEgalitarianism_Score += 1
        ThirdRawlsianScenario()

    elif MaternityLeave.lower() == "no":
        Diversity -= 1
        Productivity += 1
        RawlsianEgalitarianism_Score -= 1
        ThirdRawlsianScenario()

    else:
        print ("Invalid Choice")
        SecondRawlsianScenario()

def ThirdRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

Once you reach your office, you notice a final email.

It is from a talented, high performing intern who, despite their experience, does not have the university qualification necessary for a place at the company.

They are asking that you fund their qualification to allow them to then work for the company.

Do you accept this request?""")

    EducationFund = input ("Type 'Yes' to accept, type 'No' to ignore")

    if EducationFund.lower() == "yes": 
        Productivity -= 1
        RawlsianEgalitarianism_Score += 1
        Diversity += 1
        FourthRawlsianScenario()

    elif EducationFund.lower() == "no": 
        Productivity -= 1
        RawlsianEgalitarianism_Score -= 1
        FourthRawlsianScenario()

    else:
        print ("Invalid Choice")
        ThirdRawlsianScenario()

def FourthRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

As you start to pack up before lunch, your secretary enters with a suggestion from your superiors.

They suggest that you could give your team raises based on their economic class, with lower classes getting a higher raise.

Do you implement this policy?""")

    ClassRaise = input ("Type 'Yes' to implement, type 'No' to reject")

    if ClassRaise.lower() == "yes":
        Diversity += 1
        RawlsianEgalitarianism_Score += 1
        FifthRawlsianScenario()

    elif ClassRaise.lower() == "no":
        Diversity -= 1
        RawlsianEgalitarianism_Score -= 1
        FifthRawlsianScenario()

    else:
        print ("Invalid Choice")
        FourthRawlsianScenario()

def FifthRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

As you are eating your lunch for the day, a disabled person approaches you.

They tell you how they wish to work for the company, however due to their disability they cannot work at the office building.

This will cause them to produce inferior results due to lacking equipment at home.

Do you accept their application?""")

    DisabledHire = input ("Type 'Yes' to accept, type 'No' to reject")

    if DisabledHire.lower() == "yes":
        Diversity += 1
        Productivity -=1
        RawlsianEgalitarianism_Score += 1
        SixthRawlsianScenario()

    elif DisabledHire.lower() == "no":
        Diversity -= 1
        Productivity +=1
        RawlsianEgalitarianism_Score -= 1
        SixthRawlsianScenario()

    else:
        print ("Invalid Choice")
        FifthRawlsianScenario()

def SixthRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

Once you finally get back to your desk, you learn that your company has partnered with a charity in Cambodia in an effort to better public perception.

Your CEO has asked you if they can take a set percentage of each of your employees wages (a tax) to then send to the charity.

This money would be used to provide shelter and food to single mothers and no doubt better many lives.

What would you like to do?""")

    CambodiaCharity = input ("Type 'Yes' to tax your employees, type 'No' to refuse the tax")

    if CambodiaCharity.lower() == "yes":
        Productivity -= 1
        RawlsianEgalitarianism_Score += 1
        SeventhRawlsianScenario()

    elif CambodiaCharity.lower() == "no":
        RawlsianEgalitarianism_Score -= 1
        SeventhRawlsianScenario()

    else:
        print ("Invalid Choice")
        SixthRawlsianScenario()

def SeventhRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

As you open your email, you find an offer from a skills training company.

They are offering you a male-only training session for your entire team at a discounted price.

Do you accept the offer?""")

    MaleTraining = input ("Type 'Yes' to accept the offer, type 'No' to reject it")

    if MaleTraining.lower() == "yes":
        Diversity -= 1
        Productivity += 1
        RawlsianEgalitarianism_Score -= 1
        EighthRawlsianScenario()

    elif MaleTraining.lower() == "no":
        Diversity += 1
        Productivity -= 1
        RawlsianEgalitarianism_Score += 1
        EighthRawlsianScenario()

    else:
        print ("Invalid Choice")
        SeventhRawlsianScenario()

def EighthRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

As you work, Barren Wuffet walks into your office, asking for a raise. He is a straight white male, highly qualified and has lots of experience in your field.
In addition, he has consistently produced good results.


However, he asks for a salary higher than you would normally offer.

Despite this, do you accept his request?""")

    WuffetHire = input ("Type 'Yes' to accept, type 'No' to turn down")

    if WuffetHire.lower() == "yes":
        Diversity -= 1
        Productivity += 1
        RawlsianEgalitarianism_Score -= 1
        NinthRawlsianScenario()

    elif WuffetHire.lower() == "no":
        Productivity -= 1
        RawlsianEgalitarianism_Score += 1
        NinthRawlsianScenario()

    else:
        print ("Invalid Choice")
        EighthRawlsianScenario()

def NinthRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

As you check your email yet again, you notice a proposal from your higher ups.

They suggest that the entire company switch to working from home, with their own reasources.

As usual, employees will be rewarded by what they produce, no matter what effect their at-home resources have.

Do you accept this proposal?""")

    WorkFromHome = input ("Type 'Yes' to accept, type 'No' to turn down")

    if WorkFromHome.lower() == "yes":
        Diversity -= 1
        Productivity -= 1
        RawlsianEgalitarianism_Score -= 1
        TenthRawlsianScenario()

    elif WorkFromHome.lower() == "no":
        Diversity -= 1
        RawlsianEgalitarianism_Score += 1
        TenthRawlsianScenario()

    else:
        print ("Invalid Choice")
        NinthRawlsianScenario()

def TenthRawlsianScenario ():
    global Diversity
    global Productivity
    global RawlsianEgalitarianism_Score

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

When you are leaving work at the end up the day, you are approached by a familiar face, Bed Tundy, asking for a job.

He is a known murderer, but the government is unable to arrest him.

However, he is also very qualified for this job and has a lot of experience.

In addition, he is coloured and trans.

Do you accept his job application? """)

    TundyHire = input ("Type 'Yes' to accept, type 'No' to turn down")

    if TundyHire.lower() == "yes":
        Diversity += 1
        Productivity += 1
        RawlsianEgalitarianism_Score += 1
        RawlsianEnding()

    elif TundyHire.lower() == "no":
        Diversity -= 1
        RawlsianEgalitarianism_Score -= 1
        RawlsianEnding()

    else:
        print ("Invalid Choice")
        TenthRawlsianScenario()
    
def RawlsianEnding ():

    print (f"""Diversity: {Diversity}
Productivity: {Productivity}
Theory Score: {RawlsianEgalitarianism_Score}

Congratulations! You succesfully finished your trial day!""")

    if RawlsianEgalitarianism_Score >= 8:
        print ("You managed to follow Rawlsian Egalitarianist principles in a way that was not detrimental for the company!")

    else:
        print ("You didn't exactly follow Rawlsian Egalitarianist principles, but at least you didn't damage the company!")

    if Diversity >= 7:
        print ("Your offices are whirlwinds of colours and different opinions, allowing for more creative and ingenious teams!")

    else:
        print ("Most of your employees are white guys named Joe, but at least they get the job done!")

    if Productivity >= 7:
        print ("Your teams are incredibily effecient and get jobs done much faster than average!")

    else:
        print ("Although your teams are a bit slow, they do eventually produce results, which is better than nothing!")


    Restart = input("Would you like to play again? Type 'Yes' to restart game")

    if Restart.lower() == "yes":
        Start ()

    else:
        print ("Thank you for playing!")


#Game Start

Start ()


