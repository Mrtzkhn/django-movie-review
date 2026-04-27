function attributeValueSetter(element, attribute_name, attribute_value) {
    element.setAttribute(attribute_name, attribute_value);
}

function attributeValueChecker(element, attribute_name, check_value) {
    return element.getAttribute(attribute_name) === check_value;
}

function attributeValueRemover(element, attribute_name) {
    element.removeAttribute(attribute_name);
}