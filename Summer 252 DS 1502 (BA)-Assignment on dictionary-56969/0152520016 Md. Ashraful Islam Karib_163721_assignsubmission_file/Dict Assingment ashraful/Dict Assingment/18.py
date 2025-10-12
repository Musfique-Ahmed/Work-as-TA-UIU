universes = {
"Earth-616": {"hero": "Spider-Man", "score": 89, "challenges": {"combat": 45, "strategy": 44}},
"Earth-199999": {"hero": "Iron Man", "score": 95, "challenges": {"combat": 50, "strategy": 45}},
"Earth-1610": {"hero": "Miles Morales", "score": 78, "challenges": {"combat": 38, "strategy": 40}},
"Earth-928": {"hero": "Spider-Man 2099", "score": 92, "challenges": {"combat": 48, "strategy": 44}},
"Earth-TRN123": {"hero": "Deadpool", "score": 85, "challenges": {"combat": 43, "strategy": 42}}
}
print('Hero Rankings (by total score):')
total=0
total_combat=0
new_dict_ranking={}
max_strategy=0
new_dict={}
for key,value in universes.items():
        total+=value['score']
        total+=value['challenges']['combat']
        total+=value['challenges']['strategy']
        total_combat+=value['challenges']['combat']
        new_dict_ranking[key]={'hero':value['hero'],'total_score':total}
        new_dict[key]={"hero":value['hero'], "score":value['score'], "challenges": {"combat":value['challenges']['combat'], "strategy":value['challenges']['strategy']},'overall_rating':total}
        total=0

sorted_rank=dict(sorted(new_dict_ranking.items(),key=lambda x:x[1]['total_score'],reverse='true'))
i=1
for key,value in sorted_rank.items():
        print(f'{i}.{value['hero']} ({key})-{value['total_score']}')
        i+=1
average_combat=total_combat/len(universes)
print(f'Average Combat Score:{average_combat}')
for key,value in universes.items():
        if value['challenges']['strategy']>max_strategy:
                max_key=key
                max_hero=value['hero']
                max_strategy=value['challenges']['strategy']
print(f"Highest Strategy Score:\n{max_hero} ({max_key})-{max_strategy}")
print(f'Updated Universes with Overall Ratings:\n{new_dict}')