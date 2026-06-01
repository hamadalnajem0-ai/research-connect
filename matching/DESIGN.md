# Research Connect: AI Matching Algorithm Design

## Overview
The matching algorithm is designed to pair medical students with research projects based on a combination of technical skills, field of interest, career goals, and logistical preferences.

## Data Model

### Student Profile
```json
{
  "id": "uuid",
  "skills": ["Python", "Clinical Trials", "Statistics"],
  "interests": ["Oncology", "Public Health"],
  "career_goals": ["Medical Residency", "PhD"],
  "location_preference": "Remote",
  "availability_hours_per_week": 10
}
```

### Project Requirements
```json
{
  "id": "uuid",
  "required_skills": ["Python", "Statistics"],
  "field": "Oncology",
  "project_goals": ["Data Analysis", "Publication"],
  "location_type": "Remote",
  "min_hours_per_week": 5
}
```

## Scoring Formula

The match score $S$ is calculated as:
$S = w_1 S_{skill} + w_2 S_{interest} + w_3 S_{location} + w_4 S_{goals}$

### 1. Skill Match ($S_{skill}$) - Weight 0.4
Calculated using Jaccard Similarity between student skills and project required skills.
$S_{skill} = \frac{|StudentSkills \cap ProjectSkills|}{|StudentSkills \cup ProjectSkills|}$

### 2. Interest Match ($S_{interest}$) - Weight 0.3
Binary match if `Project.field` is in `Student.interests`.
If taxonomy is implemented, use semantic similarity.

### 3. Location Alignment ($S_{location}$) - Weight 0.2
- 1.0 if `Student.location_preference` == `Project.location_type` or Project is "Hybrid".
- 0.5 if Student is "Hybrid" and Project is "Remote" or "In-person".
- 0.0 otherwise.

### 4. Career Goal Alignment ($S_{goals}$) - Weight 0.1
Overlap between `Student.career_goals` and `Project.project_goals`.

## Taxonomy
To improve matching, we use a mapping of synonymous or related terms:
- "ML", "Machine Learning", "AI", "Artificial Intelligence" -> "Machine Learning"
- "Data Analysis", "Statistics", "R", "Python" -> "Data Science"

## Integration Points
- **API Endpoint:** `/api/match` (POST)
- **Input:** Student ID or Student Object
- **Output:** Ranked list of Project IDs with scores.

## Future ML Hooks
- Replace Jaccard Similarity with sentence embeddings (SBERT) for semantic matching.
- Train a RankNet or XGBoost Ranker once match/hire data is available.
