// NB: Dette er TypeScript-kode, ikke Python-kode!
// (TypeScript er egentlig JavaScript, men inkluderer eksplisitt typing)
// Dette eksempelet var bare for å illustrere bruk av public og private 
// i andre språk enn Python, siden Python egentlig ikke har slike 
// tilgangsmodifikatorer.

class Person {
  public navn: string;
  public alder: number;
  private _test: string;
    constructor(navn: string, alder: number) {
        this.navn = navn;
        this.alder = alder;
        this._test = "privat attributt";
    }

    public getTest(): string {
        return this._test;
    }

    private testPrivat(): void {
      this._test
        console.log("Dette er en privat metode");
    }
  }

const person = new Person("Ola", 30);
person.test