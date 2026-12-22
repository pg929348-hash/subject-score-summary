def sub_summary(score):
        if not  score:
            print("no score available")
            return
        total_sub=0
        total_score=0
        pass_sub=0
        for sub,score in score:
            total_sub+=1
            total_score+=score
            if score>=50:
                pass_sub+=1
                print("pass",sub)
                if  score>=85:
                    print("grade a",sub)
                else:
                    print("grade b",sub)
            else:
                 print("fail",sub)
                 print("grade c")
        print("average score of all subjects:-",round(total_score/total_sub,2))
        print(total_sub)
        print(total_score)
        print("pass subject:-",pass_sub)                                                     




sub_summary(score=[("maths",56),
("physics",45),
("chemistry",90),
("biology",56),
("hindi",67)])
sub_summary(score=[]
)
