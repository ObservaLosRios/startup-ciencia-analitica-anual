document.addEventListener('DOMContentLoaded', () => {
	const navLinks = document.querySelectorAll('.nav-link');
	const sections = document.querySelectorAll('.section');

	const showSection = (sectionId) => {
		sections.forEach((section) => {
			section.classList.toggle('active', section.id === sectionId);
		});
	};

	navLinks.forEach((link) => {
		link.addEventListener('click', () => {
			const target = link.dataset.section;
			navLinks.forEach((nav) => nav.classList.remove('active'));
			link.classList.add('active');
			showSection(target);
		});
	});
});
