def check_score(score):
    if (score >= 85):
        print('Grade: A - Excellent!')
    else:
        if (score >= 75):
            print('Grade: B - Good')
        else:
            if (score >= 65):
                print('Grade: C - Fair')
            else:
                if (score >= 55):
                    print('Grade: D - Pass')
                else:
                    print('Grade: E - Fail')
print('=== Score Checker ===')
print('Score 92:')
check_score(92)
print('Score 78:')
check_score(78)
print('Score 60:')
check_score(60)