import React from "react";
import { AbsoluteFill, Composition, Folder } from "remotion";
import { Personaje, PersonajeProps } from "./Personaje";
import { Grano, Papel } from "./Estilo";

// Escenas del personaje para el reel "cómo venimos" (1211). Cada una se renderiza sola y entra
// al reel como un corte a pantalla completa: la voz sigue, el personaje actúa lo que se dice.
// Los subtítulos del reel van en y 1420, así que los pies quedan arriba de 1360.

type P = Omit<PersonajeProps, "contorno">;
type Esc = { id: string; seg: number; fondo: string; personajes: P[] };

const S = 30;
const ESCENAS: Esc[] = [
  {
    // "me propusieron conseguir 20.000 personas en la waitlist de MIRA"
    id: "R-Propuesta", seg: 4.0, fondo: "fondos2/telefono.jpg",
    personajes: [{ cuerpo: "parada", caras: ["seria", "sorprendida", "emocionada"], animacion: "salto",
      cambioCada: 36, alturaCuerpo: 780, tamanoCabeza: 0.3, x: 700, piso: 1330 }],
  },
  {
    // "una app que estamos construyendo ... con inteligencia artificial"
    id: "R-Tecleando", seg: 1.8, fondo: "fondos2/pared-tartan.jpg",
    personajes: [{ cuerpo: "sentada-laptop", caras: ["seria", "mirando-de-costado"], animacion: "tecleando",
      cambioCada: 30, alturaCuerpo: 860, tamanoCabeza: 0.3, x: 500, piso: 1340 }],
  },
  {
    // "y eso funcionó súper bien"
    id: "R-Funciono", seg: 2.8, fondo: "fondos2/rosa-destellos.jpg",
    personajes: [{ cuerpo: "celular-en-alto", caras: ["sonrisa", "emocionada", "riendo"], animacion: "orgullosa",
      cambioCada: 30, alturaCuerpo: 820, tamanoCabeza: 0.3, x: 540, piso: 1330 }],
  },
  {
    // "la gente quiere formar parte de lo que estamos construyendo"
    id: "R-Equipo", seg: 2.4, fondo: "fondos2/pared-estrellas.jpg",
    personajes: [
      { cuerpo: "marc-saludando", caras: ["marc-sonrisa", "marc-riendo"], animacion: "saludar",
        cambioCada: 36, alturaCuerpo: 560, tamanoCabeza: 0.34, x: 230, piso: 1300, retraso: 8 },
      { cuerpo: "persona2-saludando", caras: ["persona2-sonrisa", "persona2-riendo"], animacion: "saludar",
        cambioCada: 36, alturaCuerpo: 560, tamanoCabeza: 0.34, x: 850, piso: 1300, retraso: 14 },
      { cuerpo: "parada", caras: ["riendo", "emocionada"], animacion: "rebote",
        cambioCada: 36, alturaCuerpo: 640, tamanoCabeza: 0.3, x: 540, piso: 1340 },
    ],
  },
  {
    // "el feedback que nos ayuda a construir un mejor producto"
    id: "R-Subiendo", seg: 2.5, fondo: "fondos2/cielo.jpg",
    personajes: [{ cuerpo: "subiendo-escalon", caras: ["sonrisa-suave", "emocionada"], animacion: "subir",
      cambioCada: 40, alturaCuerpo: 600, tamanoCabeza: 0.3, x: 240, piso: 1380 }],
  },
  {
    // "del que es simplemente hate"
    id: "R-Hate", seg: 2.0, fondo: "fondos2/rayas-mostaza.jpg",
    personajes: [{ cuerpo: "brazos-cruzados", caras: ["dudando", "asco"], animacion: "negar",
      cambioCada: 30, alturaCuerpo: 800, tamanoCabeza: 0.3, x: 540, piso: 1330 }],
  },
  {
    // "¿vamos a llegar? no tengo idea"
    id: "R-NoSe", seg: 1.9, fondo: "fondos2/pared-ondas-rombos.jpg",
    personajes: [{ cuerpo: "mano-en-cintura", caras: ["desconfiada", "mirando-de-costado"], animacion: "balanceo",
      cambioCada: 30, alturaCuerpo: 800, tamanoCabeza: 0.3, x: 540, piso: 1330 }],
  },
];

const Escena: React.FC<{ fondo: string; personajes: P[] }> = ({ fondo, personajes }) => (
  <AbsoluteFill>
    <Papel src={fondo} />
    {personajes.map((p, i) => (
      <Personaje key={i} {...p} contorno={false} />
    ))}
    <Grano fuerza={0.05} />
  </AbsoluteFill>
);

export const Reel1211: React.FC = () => (
  <Folder name="Reel1211">
    {ESCENAS.map((e) => (
      <Composition
        key={e.id}
        id={e.id}
        component={Escena}
        defaultProps={{ fondo: e.fondo, personajes: e.personajes }}
        durationInFrames={Math.round(e.seg * S)}
        fps={S}
        width={1080}
        height={1920}
      />
    ))}
  </Folder>
);

export const IDS_1211 = ESCENAS.map((e) => e.id);
