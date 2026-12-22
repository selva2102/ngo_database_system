# Matching algorithm for volunteers and campaigns

def parse_skills(skills_str):
    """Parse skills from string format (comma-separated or list)."""
    if isinstance(skills_str, list):
        return set(s.strip().lower() for s in skills_str)
    if isinstance(skills_str, str):
        return set(s.strip().lower() for s in skills_str.split(','))
    return set()

def calculate_match_score(volunteer_skills, campaign_requirements, volunteer_availability=None, campaign_volunteers_needed=None):
    """
    Calculate match score between a volunteer and campaign.
    Returns a score between 0 and 1.
    
    Args:
        volunteer_skills: List or comma-separated string of volunteer skills
        campaign_requirements: List or comma-separated string of required skills
        volunteer_availability: Hours available per week (optional)
        campaign_volunteers_needed: Total volunteers needed (optional)
    
    Returns:
        float: Match score between 0 and 1
    """
    vol_skills = parse_skills(volunteer_skills)
    camp_requirements = parse_skills(campaign_requirements)
    
    if not camp_requirements:
        return 0.0
    
    # Calculate skill overlap
    matching_skills = vol_skills & camp_requirements
    skill_match_ratio = len(matching_skills) / len(camp_requirements)
    
    score = skill_match_ratio * 100  # Base score from skill matching
    
    # Bonus for availability (if provided)
    if volunteer_availability:
        if volunteer_availability >= 10:
            score += 10
        elif volunteer_availability >= 5:
            score += 5
    
    # Normalize to 0-1 range
    return min(score / 100, 1.0)

def match_volunteer_to_campaign(volunteer_skills, campaign_requirements):
    """
    Check if volunteer matches campaign requirements.
    Returns True if there's at least one skill match.
    """
    vol_skills = parse_skills(volunteer_skills)
    camp_requirements = parse_skills(campaign_requirements)
    
    return bool(vol_skills & camp_requirements)

def find_best_matches(volunteer_skills, campaigns, limit=5):
    """
    Find the best campaign matches for a volunteer.
    
    Args:
        volunteer_skills: Volunteer's skills
        campaigns: List of campaign dictionaries with 'requirements' key
        limit: Maximum number of matches to return
    
    Returns:
        List of tuples (campaign, match_score) sorted by score descending
    """
    matches = []
    
    for campaign in campaigns:
        score = calculate_match_score(
            volunteer_skills,
            campaign.get('requirements', '')
        )
        if score > 0:
            matches.append((campaign, score))
    
    # Sort by score descending
    matches.sort(key=lambda x: x[1], reverse=True)
    
    return matches[:limit]
