function addClass(element, className) {
    element.classList.add(className);
}

function removeClass(element, className) {
    element.classList.remove(className);
}

function hasClass(element, className) {
    return element.classList.contains(className);
}

function toggleClass(element, className) {
    if (element.classList.contains(className)) {
        element.classList.remove(className); // Remove class if it exists
    } else {
        element.classList.add(className); // Add class if it doesn't exist
    }
}
