CREATE TABLE IF NOT EXISTS curriculums (
    id SERIAL PRIMARY KEY,
    year INT,
    subject VARCHAR(255),
    description TEXT
);

INSERT INTO curriculums (year, subject, description) VALUES
(5, 'Mathematics', 'Introduction to fractions, decimals, and percentages, along with foundational geometry.'),
(5, 'English', 'Developing reading comprehension and creative writing.'),
(5, 'Science', 'Exploring basic physics, chemistry, and biology.'),
(5, 'Computer Science', 'Basic coding concepts using block-based programming.'),
(6, 'Mathematics', 'Expanding on fractions, ratios, algebraic thinking.'),
(6, 'English', 'Introduction to persuasive writing and character analysis.'),
(6, 'Science', 'Forces, motion, and introductory chemical reactions.'),
(6, 'Computer Science', 'Introduction to algorithms and logical reasoning.'),
(7, 'Mathematics', 'Algebraic expressions, geometry, and statistics.'),
(7, 'English', 'Analytical reading of literature and essay writing.'),
(7, 'Science', 'Cells, organisms, and energy transfer.'),
(7, 'Computer Science', 'Building programming skills with Python.')
ON CONFLICT (id) DO NOTHING;
