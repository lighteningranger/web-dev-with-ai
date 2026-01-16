document.addEventListener('DOMContentLoaded', () => {
    const coursesContainer = document.getElementById('courses');
    const API_BASE_URL = 'http://120.0.0.1:8000';

    async function fetchData(url) {
        try {
            const response = await fetch(url);
            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }
            return await response.json();
        } catch (error) {
            console.error("Error fetching data:", error);
            return [];
        }
    }

    async function loadCoursesAndLectures() {
        const courses = await fetchData(`${API_BASE_URL}/courses`);
        const lectures = await fetchData(`${API_BASE_URL}/lectures`);

        const coursesMap = new Map();
        courses.forEach(course => {
            coursesMap.set(course.course_id, { ...course, lectures: [] });
        });

        lectures.forEach(lecture => {
            if (coursesMap.has(lecture.course_id)) {
                coursesMap.get(lecture.course_id).lectures.push(lecture);
            }
        });

        displayCourses(Array.from(coursesMap.values()));
    }

    function displayCourses(courses) {
        coursesContainer.innerHTML = ''; // Clear existing content

        if (courses.length === 0) {
            coursesContainer.innerHTML = '<p class="text-center text-gray-600 col-span-full">No courses available.</p>';
            return;
        }

        courses.forEach(course => {
            const courseCard = document.createElement('div');
            courseCard.className = 'bg-white shadow-lg rounded-lg p-6 hover:shadow-xl transition-shadow duration-300 ease-in-out';

            const courseTitle = document.createElement('h2');
            courseTitle.className = 'text-2xl font-semibold text-green-700 mb-3 border-b border-green-200 pb-2';
            courseTitle.textContent = course.course_title;
            courseCard.appendChild(courseTitle);

            if (course.lectures.length > 0) {
                const lecturesList = document.createElement('ul');
                lecturesList.className = 'list-disc list-inside space-y-2';

                // Sort lectures by lecture_no if available
                course.lectures.sort((a, b) => a.lecture_no - b.lecture_no);

                course.lectures.forEach(lecture => {
                    const lectureItem = document.createElement('li');
                    lectureItem.className = 'text-gray-700';

                    const lectureTitle = document.createElement('p');
                    lectureTitle.className = 'font-medium text-green-600';
                    lectureTitle.textContent = \`Lecture \${lecture.lecture_no}: \${lecture.lecture_title}\`;
                    lectureItem.appendChild(lectureTitle);

                    if (lecture.lecture_description) {
                        const lectureDescription = document.createElement('p');
                        lectureDescription.className = 'text-sm text-gray-500 ml-4';
                        lectureDescription.textContent = lecture.lecture_description;
                        lectureItem.appendChild(lectureDescription);
                    }
                    lecturesList.appendChild(lectureItem);
                });
                courseCard.appendChild(lecturesList);
            } else {
                const noLectures = document.createElement('p');
                noLectures.className = 'text-gray-500 italic';
                noLectures.textContent = 'No lectures for this course yet.';
                courseCard.appendChild(noLectures);
            }

            coursesContainer.appendChild(courseCard);
        });
    }

    loadCoursesAndLectures();
});