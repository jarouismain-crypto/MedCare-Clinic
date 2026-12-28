(() => {
  const root = document.documentElement;
  const themeToggle = document.getElementById('themeToggle');
  const savedTheme = localStorage.getItem('medcare-theme') || 'light';

  const setTheme = (theme) => {
    root.setAttribute('data-bs-theme', theme);
    localStorage.setItem('medcare-theme', theme);
    if (themeToggle) {
      themeToggle.innerHTML = theme === 'dark'
        ? '<i class="bi bi-sun"></i>'
        : '<i class="bi bi-moon-stars"></i>';
    }
  };

  setTheme(savedTheme);
  themeToggle?.addEventListener('click', () => {
    setTheme(root.getAttribute('data-bs-theme') === 'dark' ? 'light' : 'dark');
  });

  const observer = new IntersectionObserver((entries) => {
    entries.forEach((entry) => {
      if (entry.isIntersecting) {
        entry.target.classList.add('visible');
        observer.unobserve(entry.target);
      }
    });
  }, { threshold: 0.12 });

  document.querySelectorAll('.reveal').forEach((element) => observer.observe(element));

  document.querySelectorAll('.toast').forEach((toastElement) => {
    if (window.bootstrap) {
      const toast = bootstrap.Toast.getOrCreateInstance(toastElement, { delay: 4500 });
      toast.show();
    }
  });

  const dateInput = document.querySelector('input[type="date"]');
  if (dateInput && !dateInput.min) {
    const today = new Date();
    const localDate = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
      .toISOString()
      .split('T')[0];
    dateInput.min = localDate;
  }
})();
