/*
 * Gifffer, click-to-play animated GIFs.
 *
 * Based on Gifffer 1.5.4 by Krasimir Tsonev (MIT License),
 * https://github.com/krasimir/gifffer
 *
 * Changed for BJC so that the animations can be used with a keyboard and a
 * screen reader, and fit narrow screens:
 *  - The control is a real <button type="button">. It is not hidden from
 *    assistive technology (1.5.4 sets aria-hidden="true" on it).
 *  - The button is named "Play animation: <description>" and, while playing,
 *    "Stop animation: <description>". The description is the alt text the
 *    page already has on the <img> (or data-gifffer-alt).
 *  - The playing <img> keeps that alt text.
 *  - The container has max-width: 100% and keeps its aspect ratio, instead of
 *    a fixed pixel width and height.
 *  - The play icon is white on a darker circle so that it is visible on any
 *    picture.
 *
 * Usage is unchanged: <img data-gifffer="animation.gif" alt="..."> and
 * a call to Gifffer().
 */
;(function (root, factory) {
  if (typeof exports === 'object' && typeof module === 'object') {
    module.exports = factory();
  } else {
    root.Gifffer = factory();
  }
})(this, function () {
  if (typeof window === 'undefined' || typeof document === 'undefined') {
    return;
  }

  var PLAY_SIZE = 60;

  var STRINGS = {
    en: { play: 'Play animation', stop: 'Stop animation' },
    es: { play: 'Reproducir animación', stop: 'Detener animación' }
  };

  function strings(element) {
    var langHolder = element.closest('[lang]');
    var lang = ((langHolder && langHolder.getAttribute('lang')) || 'en').slice(0, 2).toLowerCase();
    return STRINGS[lang] || STRINGS.en;
  }

  function buttonLabel(action, description) {
    return description ? action + ': ' + description : action;
  }

  function Gifffer() {
    var images = document.querySelectorAll('[data-gifffer]');
    var containers = [];
    for (var index = 0; index < images.length; index++) {
      process(images[index], containers);
    }
    return containers;
  }

  function createPlayIcon() {
    var play = document.createElement('span');
    play.className = 'gifffer-play-button';
    play.setAttribute('aria-hidden', 'true');
    play.setAttribute('style', [
      'display:block',
      'width:' + PLAY_SIZE + 'px',
      'height:' + PLAY_SIZE + 'px',
      'border-radius:' + PLAY_SIZE / 2 + 'px',
      'background:rgba(0, 0, 0, 0.6)',
      'position:absolute',
      'top:50%',
      'left:50%',
      'margin:-' + PLAY_SIZE / 2 + 'px'
    ].join(';'));

    var triangle = document.createElement('span');
    triangle.setAttribute('style', [
      'display:block',
      'width:0',
      'height:0',
      'border-top:14px solid transparent',
      'border-bottom:14px solid transparent',
      'border-left:14px solid #fff',
      'position:absolute',
      'left:26px',
      'top:16px'
    ].join(';'));
    play.appendChild(triangle);
    return play;
  }

  function process(image, containers) {
    var url = image.getAttribute('data-gifffer');
    var duration = parseInt(image.getAttribute('data-gifffer-duration'), 10);
    var description = image.getAttribute('alt') || image.getAttribute('data-gifffer-alt') || '';
    var text = strings(image);
    var playing = false;
    var durationTimeout;

    var canvas = document.createElement('canvas');
    if (!(canvas.getContext && canvas.getContext('2d'))) {
      // No canvas support: leave the animated image as it is.
      image.src = url;
      return;
    }

    image.onload = function () {
      var width = parseInt(image.getAttribute('data-gifffer-width'), 10) || image.width;
      var height = parseInt(image.getAttribute('data-gifffer-height'), 10) || image.height;

      var container = document.createElement('button');
      container.type = 'button';
      container.className = ((image.getAttribute('class') || '') + ' gifffer-container').trim();
      if (image.id) { container.id = image.id; }
      container.setAttribute('aria-label', buttonLabel(text.play, description));
      container.setAttribute('style', [
        'display:block',
        'position:relative',
        'cursor:pointer',
        'background:none',
        'border:none',
        'padding:0',
        'width:' + width + 'px',
        'max-width:100%',
        'aspect-ratio:' + width + ' / ' + height
      ].join(';'));

      var play = createPlayIcon();

      // The first frame, drawn once, is what shows while the animation is stopped.
      canvas.width = width;
      canvas.height = height;
      canvas.getContext('2d').drawImage(image, 0, 0, width, height);
      canvas.setAttribute('aria-hidden', 'true');
      canvas.setAttribute('style', 'display:block;width:100%;height:100%;');

      var animation = null;

      function stop() {
        clearTimeout(durationTimeout);
        playing = false;
        if (animation) { container.removeChild(animation); }
        animation = null;
        container.appendChild(canvas);
        container.appendChild(play);
        container.setAttribute('aria-label', buttonLabel(text.play, description));
      }

      function start() {
        playing = true;
        animation = document.createElement('img');
        animation.setAttribute('alt', description);
        animation.setAttribute('style', 'display:block;width:100%;height:100%;padding:0;');
        // Set the source after insertion so the animation starts from its first frame.
        setTimeout(function () { if (animation) { animation.src = url; } }, 0);
        container.removeChild(play);
        container.removeChild(canvas);
        container.appendChild(animation);
        container.setAttribute('aria-label', buttonLabel(text.stop, description));
        if (duration > 0) {
          durationTimeout = setTimeout(stop, duration);
        }
      }

      container.addEventListener('click', function () {
        if (playing) { stop(); } else { start(); }
      });

      container.appendChild(canvas);
      container.appendChild(play);
      image.parentNode.replaceChild(container, image);
      containers.push(container);
    };

    image.style.display = 'block';
    image.src = url;
  }

  return Gifffer;
});
