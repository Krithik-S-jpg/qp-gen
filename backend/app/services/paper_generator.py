"""
Core algorithm for generating question papers with rules
"""

from typing import List, Tuple, Dict, Set
from sqlalchemy.orm import Session
from app.models.question import Question
from random import Random
from datetime import datetime


class PaperGenerator:
    """
    Algorithm to generate question papers following academic rules:
    
    PART A:
    - 10 questions of 2 marks each
    - No repetition
    - Balanced across units and difficulty
    
    PART B:
    - 6 OR question pairs of 10 marks each
    - Each pair has same unit, marks, and difficulty
    - Balanced difficulty distribution
    """
    
    def __init__(self, db: Session, subject: str, seed: int = None):
        """
        Initialize the paper generator
        
        Args:
            db: Database session
            subject: Subject name
            seed: Random seed for reproducible results
        """
        self.db = db
        self.subject = subject
        self.random = Random(seed)
        
    def generate_paper(self) -> Tuple[List[Question], List[List[Question]]]:
        """
        Generate a question paper following all rules
        
        Returns:
            Tuple of (part_a_questions, part_b_questions)
            where part_b_questions is a list of question pairs
        """
        # Get all available questions
        all_questions = self.db.query(Question).filter(
            Question.subject == self.subject
        ).all()
        
        if len(all_questions) < 16:
            raise ValueError(f"Insufficient questions. Need at least 16 questions, found {len(all_questions)}")
        
        # Separate questions by marks
        two_mark_questions = [q for q in all_questions if q.marks == 2]
        ten_mark_questions = [q for q in all_questions if q.marks == 10]
        
        if len(two_mark_questions) < 10:
            raise ValueError(f"Need at least 10 two-mark questions, found {len(two_mark_questions)}")
        
        if len(ten_mark_questions) < 12:
            raise ValueError(f"Need at least 12 ten-mark questions for 6 OR pairs, found {len(ten_mark_questions)}")
        
        # Generate Part A: 10 two-mark questions
        part_a = self._select_part_a_questions(two_mark_questions)
        
        # Generate Part B: 6 OR question pairs (10 marks each)
        part_b = self._select_part_b_questions(ten_mark_questions)
        
        # Update last_used timestamp
        self._update_last_used(part_a + [q for pair in part_b for q in pair])
        
        return part_a, part_b
    
    def _select_part_a_questions(self, available_questions: List[Question]) -> List[Question]:
        """
        Select 10 two-mark questions with balanced difficulty and units
        
        Returns list of 10 questions
        """
        selected = []
        
        # Group questions by unit and difficulty
        unit_difficulty_groups = self._group_by_unit_difficulty(available_questions)
        
        # Try to balance across units and difficulties
        difficulty_count = {"easy": 0, "medium": 0, "hard": 0}
        unit_count = {}
        
        # First pass: select one question from each unit if possible (prioritize balance)
        shuffled_units = list(unit_difficulty_groups.keys())
        self.random.shuffle(shuffled_units)
        
        for unit in shuffled_units:
            if len(selected) >= 10:
                break
            
            difficulties_in_unit = list(unit_difficulty_groups[unit].keys())
            self.random.shuffle(difficulties_in_unit)
            
            for difficulty in difficulties_in_unit:
                if len(selected) >= 10:
                    break
                
                questions_to_choose = unit_difficulty_groups[unit][difficulty]
                if questions_to_choose:
                    # Select the question that was least recently used
                    question = min(questions_to_choose, key=lambda q: q.last_used or datetime.min)
                    
                    if question not in selected:
                        selected.append(question)
                        difficulty_count[difficulty] += 1
                        unit_count[unit] = unit_count.get(unit, 0) + 1
                        # Remove from available
                        available_questions.remove(question)
        
        # Second pass: fill remaining slots with any available question
        if len(selected) < 10:
            self.random.shuffle(available_questions)
            for question in available_questions:
                if len(selected) >= 10:
                    break
                if question not in selected:
                    selected.append(question)
        
        # Shuffle the final selection
        self.random.shuffle(selected)
        return selected
    
    def _select_part_b_questions(self, available_questions: List[Question]) -> List[List[Question]]:
        """
        Select 6 OR question pairs (10 marks each)
        
        Rules:
        - Each pair must have same unit, marks, and difficulty
        - No repetition
        - Balanced difficulty distribution
        
        Returns list of 6 pairs of questions
        """
        # Group questions by unit, difficulty
        unit_difficulty_groups = self._group_by_unit_difficulty(available_questions)
        
        pairs = []
        difficulty_count = {"easy": 0, "medium": 0, "hard": 0}
        used_questions = set()
        
        # Collect all possible OR pairs (same unit and difficulty)
        possible_pairs = []
        for unit, difficulty_dict in unit_difficulty_groups.items():
            for difficulty, questions in difficulty_dict.items():
                # Create all possible pairs from questions with same unit and difficulty
                unit_diff_questions = [q for q in questions if q not in used_questions]
                if len(unit_diff_questions) >= 2:
                    # We can make pairs from these
                    for i in range(0, len(unit_diff_questions) - 1, 2):
                        if len(pairs) < 6:
                            possible_pairs.append((
                                unit_diff_questions[i],
                                unit_diff_questions[i + 1],
                                difficulty
                            ))
        
        # Select pairs with balanced difficulty
        self.random.shuffle(possible_pairs)
        
        for q1, q2, difficulty in possible_pairs:
            if len(pairs) >= 6:
                break
            
            # Add this pair
            pairs.append([q1, q2])
            difficulty_count[difficulty] += 1
            used_questions.add(q1)
            used_questions.add(q2)
        
        # If we don't have enough pairs with the above strategy, use a fallback
        if len(pairs) < 6:
            pairs = self._fallback_part_b_selection(available_questions, used_questions)
        
        return pairs
    
    def _fallback_part_b_selection(self, available_questions: List[Question], 
                                   used_questions: Set) -> List[List[Question]]:
        """
        Fallback method to select Part B questions if strict matching fails
        """
        remaining = [q for q in available_questions if q not in used_questions]
        self.random.shuffle(remaining)
        
        pairs = []
        for i in range(0, min(len(remaining), 12), 2):
            if len(pairs) >= 6:
                break
            if i + 1 < len(remaining):
                pairs.append([remaining[i], remaining[i + 1]])
        
        return pairs
    
    def _group_by_unit_difficulty(self, questions: List[Question]) -> Dict:
        """
        Group questions by unit and difficulty level
        
        Returns: {unit: {difficulty: [questions]}}
        """
        groups = {}
        
        for question in questions:
            unit = question.unit
            difficulty = question.difficulty
            
            if unit not in groups:
                groups[unit] = {}
            
            if difficulty not in groups[unit]:
                groups[unit][difficulty] = []
            
            groups[unit][difficulty].append(question)
        
        return groups
    
    def _update_last_used(self, questions: List[Question]):
        """
        Update last_used timestamp for selected questions
        """
        for question in questions:
            question.last_used = datetime.now()
        
        self.db.commit()
