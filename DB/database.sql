CREATE DATABASE IF NOT EXISTS course_db;
USE course_db;

CREATE TABLE Animations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    original_title VARCHAR(255),
    type ENUM('film', 'series') NOT NULL,
    release_year INT,
    duration_minutes INT,
    description TEXT,
    studio VARCHAR(100),
    age_rating VARCHAR(10),
    rating DECIMAL(3,1),
    genres VARCHAR(255),
    platforms VARCHAR(255),
    directors VARCHAR(255)
);

INSERT INTO Animations
(title, original_title, type, release_year, duration_minutes, description, studio, age_rating, rating, genres, platforms, directors)
VALUES
('Toy Story', 'Toy Story', 'film', 1995, 81, 'Toys come to life when humans are not around.', 'Pixar', 'G', 8.3, 'comedy, adventure, family', 'Disney+, Netflix', 'John Lasseter'),
('The Lion King', 'The Lion King', 'film', 1994, 88, 'A young lion prince flees his kingdom after his father''s death.', 'Disney', 'G', 8.5, 'drama, adventure, musical', 'Disney+, Disney+', 'Roger Allers, Rob Minkoff'),
('Frozen', 'Frozen', 'film', 2013, 102, 'A fearless princess sets off to find her estranged sister.', 'Disney', 'PG', 7.4, 'musical, adventure, fantasy', 'Disney+, Netflix', 'Chris Buck, Jennifer Lee'),
('Shrek', 'Shrek', 'film', 2001, 90, 'A grumpy ogre rescues a princess.', 'DreamWorks', 'PG', 7.9, 'comedy, adventure, fairy tale', 'Netflix, Peacock', 'Andrew Adamson'),
('Spirited Away', 'Spirited Away', 'film', 2001, 125, 'A girl navigates a spirit world to save her parents.', 'Studio Ghibli', 'PG', 8.6, 'fantasy, adventure', 'Max, Netflix', 'Hayao Miyazaki'),
('Finding Nemo', 'Finding Nemo', 'film', 2003, 100, 'A clownfish searches for his lost son.', 'Pixar', 'G', 8.2, 'adventure, comedy', 'Disney+', 'Andrew Stanton'),
('Up', 'Up', 'film', 2009, 96, 'An old man flies his house with balloons.', 'Pixar', 'PG', 8.3, 'adventure, comedy, drama', 'Disney+', 'Pete Docter'),
('How to Train Your Dragon', 'How to Train Your Dragon', 'film', 2010, 98,'A young Viking befriends a dragon and changes his village forever.','DreamWorks', 'PG', 8.1, 'fantasy, adventure', 'Netflix, Peacock', 'Dean DeBlois, Chris Sanders'),
('Inside Out', 'Inside Out', 'film', 2015, 95,'Emotions inside a girl’s mind struggle to guide her through life changes.','Pixar', 'PG', 8.1, 'family, comedy, fantasy', 'Disney+', 'Pete Docter'),
('Zootopia', 'Zootopia', 'film', 2016, 108,'A rabbit cop and a fox uncover a conspiracy in a modern animal city.','Disney', 'PG', 8.0, 'comedy, adventure, crime', 'Disney+', 'Byron Howard, Rich Moore'),
('Kung Fu Panda', 'Kung Fu Panda', 'film', 2008, 92,'A clumsy panda becomes the chosen Dragon Warrior.','DreamWorks', 'PG', 7.6, 'action, comedy, adventure', 'Netflix, Peacock', 'Mark Osborne, John Stevenson'),
('Coco', 'Coco', 'film', 2017, 105,'A boy journeys into the Land of the Dead to discover his family history.','Pixar', 'PG', 8.4, 'family, fantasy, musical', 'Disney+', 'Lee Unkrich');



CREATE TABLE News (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);