import random


class Project:
    def __init__(self, year: str, name:str, summary:str, scope:str=""):
        self.year = year
        self.name = name
        self.summary = summary
        self.scope = scope



class YearProjects:
    def __init__(self ,year: str):
        self.year = year
        self.projects  = []

    def add(self, v: Project):
        self.projects.append(v)

    def get_random_project(self):
        one = random.sample(self.projects, 1)
        return one[0]



def build_projects( projects ):
    project_cache = {}
    for pro in projects:
        year = pro["Year"]
        name = pro["Name"]
        summary = pro["Summary"]

        p = Project(year, name, summary)
        if year not in project_cache:
            obj = YearProjects(year)
            project_cache[year] = obj
            obj.add( p )
        else:
            obj = project_cache[year]
            obj.add( p )

    return project_cache




def pick_rand_project(project_cache, pick_year ):
    keys = list(project_cache.keys())
    num = random.choice( pick_year )
    yy = random.sample(keys, num)

    yy.sort()

    out_list=[]
    for y in yy:
        if y not in project_cache:
            print("Year {y} not in project ")
            exit(-1)
            return
        prj = project_cache[y].get_random_project()
        out = {
            "Year": y,
            "Name": prj.name ,
            "Summary": prj.summary
        }
        out_list.append(out )
    return out_list
