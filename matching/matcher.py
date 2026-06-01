import json

class Matcher:
    def __init__(self, taxonomy_path='taxonomy.json', weights=None):
        try:
            with open(taxonomy_path, 'r') as f:
                self.taxonomy = json.load(f)
        except FileNotFoundError:
            self.taxonomy = {}
        
        self.reverse_taxonomy = {}
        for canonical, synonyms in self.taxonomy.items():
            for syn in synonyms:
                self.reverse_taxonomy[syn.lower()] = canonical

        # Default weights
        self.weights = weights or {
            'skill': 0.4,
            'interest': 0.3,
            'location': 0.2,
            'availability': 0.1
        }

    def normalize_skill(self, skill):
        return self.reverse_taxonomy.get(skill.lower(), skill.lower())

    def calculate_score(self, student, project):
        explanations = []
        
        # 1. Skill Match (Weighted Jaccard-like)
        # We give more weight to required skills that the student actually has.
        student_skills = set(self.normalize_skill(s) for s in student.get('skills', []))
        project_skills = set(self.normalize_skill(s) for s in project.get('required_skills', []))
        
        if not project_skills:
            skill_score = 1.0
            explanations.append("Project has no specific skill requirements.")
        else:
            intersection = student_skills.intersection(project_skills)
            skill_score = len(intersection) / len(project_skills)
            explanations.append(f"Matched {len(intersection)} out of {len(project_skills)} required skills.")

        # 2. Interest/Field Match
        student_interests = set(i.lower() for i in student.get('interests', []))
        project_field = project.get('field', '').lower()
        if project_field in student_interests:
            interest_score = 1.0
            explanations.append(f"Project field '{project_field}' matches student interests.")
        else:
            interest_score = 0.0
            explanations.append(f"Project field '{project_field}' does not match student interests.")

        # 3. Location Alignment
        s_loc = student.get('location_preference', 'Remote')
        p_loc = project.get('location_type', 'Remote')
        
        if s_loc == p_loc or p_loc == 'Hybrid' or s_loc == 'Hybrid':
            location_score = 1.0
            explanations.append(f"Location preference ({s_loc}) is compatible with project ({p_loc}).")
        else:
            location_score = 0.0
            explanations.append(f"Location mismatch: Student prefers {s_loc}, project is {p_loc}.")

        # 4. Availability Fit
        s_hours = student.get('availability_hours_per_week', 0)
        p_hours = project.get('min_hours_per_week', 0)
        
        if s_hours >= p_hours and p_hours > 0:
            availability_score = 1.0
            explanations.append(f"Student availability ({s_hours}h/wk) meets project minimum ({p_hours}h/wk).")
        elif p_hours == 0:
            availability_score = 1.0
            explanations.append("No minimum hour requirement for this project.")
        else:
            availability_score = s_hours / p_hours if p_hours > 0 else 0
            explanations.append(f"Student availability ({s_hours}h/wk) is less than project minimum ({p_hours}h/wk).")

        total_score = (self.weights['skill'] * skill_score + 
                       self.weights['interest'] * interest_score + 
                       self.weights['location'] * location_score + 
                       self.weights['availability'] * availability_score)
        
        return round(total_score, 2), explanations

    def match_all(self, student, projects):
        results = []
        for project in projects:
            score, explanation = self.calculate_score(student, project)
            results.append({
                'project_id': project.get('id'),
                'score': score,
                'explanation': explanation
            })
        
        # Sort by score descending
        results.sort(key=lambda x: x['score'], reverse=True)
        return results

if __name__ == "__main__":
    # Test case
    matcher = Matcher('taxonomy.json')
    
    test_student = {
        "skills": ["Python", "Clinical Trials"],
        "interests": ["Oncology"],
        "career_goals": ["Publication"],
        "location_preference": "Remote",
        "availability_hours_per_week": 10
    }
    
    test_projects = [
        {
            "id": "p1",
            "required_skills": ["Python", "Statistics"],
            "field": "Oncology",
            "project_goals": ["Publication"],
            "location_type": "Remote",
            "min_hours_per_week": 5
        },
        {
            "id": "p2",
            "required_skills": ["Machine Learning"],
            "field": "Cardiology",
            "project_goals": ["Data Analysis"],
            "location_type": "In-person",
            "min_hours_per_week": 15
        }
    ]
    
    matches = matcher.match_all(test_student, test_projects)
    print(json.dumps(matches, indent=2))
