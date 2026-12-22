def subject_summary(scores):
    if not  scores:
        print("scores not available")
        return
    total_sub=0
    total_scores=0
    pass_sub=0
    for sub,score in scores:
        total_sub+=1
        total_scores+=score
        
        if score>=50:
            print("pass",sub,score)
            pass_sub+=1
        else:
            print("fail",sub,score)
    for sub,score in scores:
        if score>=85:
            print("GRADE A",score)
        elif score>=50:
             print("GRADE B",score)
        else:
             print("GRADE C",score)
    print("average of scores:-",round(total_scores/total_sub,2))
    print("total pass subjects:-",pass_sub)  
           
subject_summary(scores=[])             
subject_summary(scores=[("maths",91),
("science",48),
("english",76),
("history",29)
])
