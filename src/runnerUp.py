if __name__ == '__main__':
    n = int(input())
    arr = map(int, input().split())
    
    scores = list(arr)

    
    # Sort the scores in descending order
    sorted_scores = sorted(scores, reverse=True)
    
    # Find the maximum score
    max_score = max(sorted_scores)
    
    # Find the runner-up score
    runner_up_score = max([score for score in sorted_scores if score < max_score])
    
    print(runner_up_score)