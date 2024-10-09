// src/PixiApp.js
import * as PIXI from 'pixi.js';

class PixiApp {
  constructor(options = {}) {
    this.app = new PIXI.Application({
      width: options.width || window.innerWidth,
      height: options.height || window.innerHeight,
      backgroundColor: options.backgroundColor || 0x1099bb,
      resolution: window.devicePixelRatio || 1,
      autoDensity: true,
      ...options,
    });

    // Handle window resize
    window.addEventListener('resize', this.resize.bind(this));
  }

  resize() {
    this.app.renderer.resize(window.innerWidth, window.innerHeight);
  }

  destroy() {
    window.removeEventListener('resize', this.resize.bind(this));
    this.app.destroy(true, { children: true });
  }
}

export default PixiApp;
