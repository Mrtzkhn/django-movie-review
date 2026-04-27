/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./**/templates/**/*.html"],
  theme: {
    screens: {
      'xxs': '420px',
      // => @media (min-width: 420px) { ... }

      'max-xs': {max: '510px'},
      // => @media (max-width: 510px) { ... }

      'sm': "576px",
      // => @media (min-width: 576px) { ... }

      'xxs-sm': {min:"420px", max:"576px"},
      // => @media (min-width: 420px) and (max-width: 576px)

      'md': "768px",
      // => @media (min-width: 768px) { ... }

      'lg': "900px",
      // => @media (min-width: 900px) { ... }

      'max-lg': {max: '900px'},
      // => @media (max-width: 900px) { ... }

      'xxs-lg': { min: '420px', max: '900px' },
      // => @media (min-width: 420px) and (max-width: 900px)

      'sm-lg': { min: '576px', max: '900px' },
      // => @media (min-width: 576px) and (max-width: 900px)

    },
    extend: {
      colors: {
        backGroundColor: "#191919",
        overlay: "#1c1c1c",
        overlay2: "#212121",

        containerBorderColor: "#3f3f3d",

        separatorColor:'#3f3f3d',

        messageColor: 'rgb(31, 41, 55)',
        messageTextColor: 'rgb(209, 213, 219)',

        inputColor: '#1c1c1c',
        inputTextColor: "rgb(209 213 219)",
        inputBorderColor: '#3f3f3d',
        inputFocusColor: "hsl(45, 100%, 50%)",

        buttonColor: '#4a6565',
        buttonColor2: 'hsl(42,58%,41%)',
        buttonColor3: '#1c1c1c',
        buttonColor4: 'rgb(209, 213, 219)',
        buttonBorderColor: '#3f3f3d',
        buttonBorderColor2: '#F39C12',
        buttonTextColor: "#dcdbd9",

        iconColor: '#efefac',
        iconColor2: '#d8d4c9',

        eyeIconColor: 'rgb(156 163 175)',
        eyeIconHoverColor: 'rgb(129,171,223)',

        textColor: "#fdfae9",
        textMutedColor: '#d5c5c5',
        textWarnColor: "rgb(248 113 113)",

        linkColor: 'rgb(129,171,223)',
        linkColor2: '#d4e4ec',
        linkHoverColor: 'hsl(44,85%,64%)',

        sliderColor: '#191919',
        sliderPointerColor: 'rgb(232,107,22)'
      },
    },
  },
  plugins: [],
};
